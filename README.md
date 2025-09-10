# Instagram Username Extractor

A Python script that extracts Instagram usernames from Instagram URLs in CSV files.

## Features

- **Instagram-focused**: Specifically designed for Instagram URL extraction
- **Auto-detection**: Automatically detects Instagram URL columns in CSV files
- **Progress tracking**: Shows progress for large files
- **Error handling**: Graceful handling of invalid URLs
- **Flexible input**: Works with various CSV formats and delimiters

## Usage

### Basic Usage
```bash
python instagram_username_extractor.py input_file.csv
```

### Specify Output File
```bash
python instagram_username_extractor.py input_file.csv -o output_file.csv
```

### Specify Instagram URL Column
```bash
python instagram_username_extractor.py input_file.csv -c "instagram_url"
```

### Test Single Instagram URL
```bash
python instagram_username_extractor.py --test "https://instagram.com/username"
```

## Supported Instagram URL Formats

- `https://instagram.com/username`
- `https://www.instagram.com/username`
- `https://instagr.am/username`

## Output

The script adds two new columns to your CSV:
- `instagram_username`: The extracted Instagram username
- `extraction_status`: Success/failure status

## Example

Input CSV:
```csv
name,instagram_url
John Doe,https://instagram.com/johndoe
Jane Smith,https://instagram.com/janesmith
```

Output CSV:
```csv
name,instagram_url,instagram_username,extraction_status
John Doe,https://instagram.com/johndoe,johndoe,Success
Jane Smith,https://instagram.com/janesmith,janesmith,Success
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Files

- `instagram_username_extractor.py` - Main script (Instagram-only version)
- `username_extractor.py` - Multi-platform version (if you need other social media platforms)
- `example_influencers.csv` - Example CSV file for testing
