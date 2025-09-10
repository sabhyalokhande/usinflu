#!/usr/bin/env python3
"""
Instagram Username Extractor from URLs
Extracts Instagram usernames from URLs in CSV files.
"""

import csv
import re
import sys
import argparse
from urllib.parse import urlparse
from pathlib import Path


class InstagramUsernameExtractor:
    def __init__(self):
        # Instagram URL patterns
        self.instagram_patterns = [
            r'instagram\.com/([^/?]+)',
            r'instagr\.am/([^/?]+)'
        ]
        
        # Compile patterns for efficiency
        self.compiled_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.instagram_patterns]

    def extract_instagram_username(self, url):
        """
        Extract Instagram username from a URL.
        
        Args:
            url (str): The URL to extract username from
            
        Returns:
            str: The Instagram username or None if no match found
        """
        if not url or not isinstance(url, str):
            return None
            
        # Clean the URL
        url = url.strip()
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        try:
            # Check each Instagram pattern
            for pattern in self.compiled_patterns:
                match = pattern.search(url)
                if match:
                    username = match.group(1)
                    # Clean username (remove extra characters)
                    username = re.sub(r'[^\w.-]', '', username)
                    if username and username not in ['p', 'reel', 'tv', 'stories']:  # Skip common non-username paths
                        return username
            
            return None
            
        except Exception as e:
            print(f"Error processing URL {url}: {e}")
            return None

    def process_csv(self, input_file, output_file=None, url_column=None):
        """
        Process a CSV file and extract Instagram usernames from URLs.
        
        Args:
            input_file (str): Path to input CSV file
            output_file (str): Path to output CSV file (optional)
            url_column (str): Name of the column containing URLs (optional)
        """
        input_path = Path(input_file)
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")
            
        # Determine output file
        if output_file is None:
            output_file = input_path.parent / f"{input_path.stem}_instagram_usernames{input_path.suffix}"
        
        results = []
        
        try:
            with open(input_path, 'r', encoding='utf-8') as infile:
                # Try to detect delimiter
                sample = infile.read(1024)
                infile.seek(0)
                sniffer = csv.Sniffer()
                delimiter = sniffer.sniff(sample).delimiter
                
                reader = csv.DictReader(infile, delimiter=delimiter)
                
                # Get all column names
                fieldnames = reader.fieldnames
                if not fieldnames:
                    raise ValueError("CSV file appears to be empty or invalid")
                
                # Find URL column
                if url_column:
                    if url_column not in fieldnames:
                        raise ValueError(f"Column '{url_column}' not found in CSV")
                    url_col = url_column
                else:
                    # Auto-detect Instagram URL column
                    url_col = self._detect_instagram_url_column(fieldnames)
                    if not url_col:
                        raise ValueError("Could not detect Instagram URL column. Please specify with --url-column")
                
                print(f"Processing CSV file: {input_file}")
                print(f"Using URL column: {url_col}")
                print(f"Output file: {output_file}")
                
                # Add new columns for results
                new_fieldnames = fieldnames + ['instagram_username', 'extraction_status']
                
                for row_num, row in enumerate(reader, start=2):  # Start at 2 because header is row 1
                    url = row.get(url_col, '').strip()
                    
                    if not url:
                        row['instagram_username'] = ''
                        row['extraction_status'] = 'No URL provided'
                    else:
                        username = self.extract_instagram_username(url)
                        if username:
                            row['instagram_username'] = username
                            row['extraction_status'] = 'Success'
                        else:
                            row['instagram_username'] = ''
                            row['extraction_status'] = 'No Instagram username found'
                    
                    results.append(row)
                    
                    # Progress indicator
                    if row_num % 100 == 0:
                        print(f"Processed {row_num - 1} rows...")
            
            # Write results to output file
            with open(output_file, 'w', encoding='utf-8', newline='') as outfile:
                writer = csv.DictWriter(outfile, fieldnames=new_fieldnames)
                writer.writeheader()
                writer.writerows(results)
            
            print(f"\nProcessing complete!")
            print(f"Total rows processed: {len(results)}")
            
            # Show summary
            success_count = sum(1 for row in results if row['extraction_status'] == 'Success')
            print(f"Successful Instagram username extractions: {success_count}")
            print(f"Failed extractions: {len(results) - success_count}")
            
        except Exception as e:
            print(f"Error processing CSV file: {e}")
            raise

    def _detect_instagram_url_column(self, fieldnames):
        """Detect which column likely contains Instagram URLs."""
        instagram_keywords = ['instagram', 'ig', 'insta']
        
        for fieldname in fieldnames:
            fieldname_lower = fieldname.lower()
            if any(keyword in fieldname_lower for keyword in instagram_keywords):
                return fieldname
        
        # If no obvious match, return the first column
        return fieldnames[0] if fieldnames else None

    def extract_from_text(self, text):
        """Extract all Instagram usernames from a text containing URLs."""
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
        results = []
        
        for url in urls:
            username = self.extract_instagram_username(url)
            if username:
                results.append(username)
        
        return results


def main():
    parser = argparse.ArgumentParser(description='Extract Instagram usernames from URLs in CSV files')
    parser.add_argument('input_file', nargs='?', help='Input CSV file path')
    parser.add_argument('-o', '--output', help='Output CSV file path (optional)')
    parser.add_argument('-c', '--url-column', help='Name of the column containing Instagram URLs')
    parser.add_argument('--test', help='Test with a single Instagram URL instead of CSV file')
    
    args = parser.parse_args()
    
    extractor = InstagramUsernameExtractor()
    
    if args.test:
        # Test mode with single URL
        username = extractor.extract_instagram_username(args.test)
        if username:
            print(f"Instagram Username: {username}")
        else:
            print("No Instagram username found in the URL")
    elif args.input_file:
        # CSV processing mode
        try:
            extractor.process_csv(args.input_file, args.output, args.url_column)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        print("Please provide either an input CSV file or use --test with an Instagram URL")
        sys.exit(1)


if __name__ == "__main__":
    main()
