# Scripts Directory

This directory contains automation and utility scripts for the POEditor MCP Server.

## Available Scripts

### `demo_workflow.py`

Interactive demonstration script that showcases the complete POEditor MCP system workflow.

**Features:**
- Project structure overview
- Complete workflow demonstration  
- Direct MCP API usage examples
- Help and documentation links

**Usage:**
```bash
python scripts/demo_workflow.py
```

**Options:**
1. View project structure
2. Run complete workflow demo
3. Test direct MCP API usage
4. Show help and documentation
5. Exit

## Future Scripts

This directory is designed to be extensible. You can add additional automation scripts such as:

- **Batch Operations**: Scripts for bulk project operations
- **Reporting**: Automated report generation
- **Monitoring**: Health checks and status monitoring
- **Integration**: CI/CD pipeline integrations
- **Scheduling**: Cron job setup and management

## Development

### Adding New Scripts

When adding new scripts to this directory:

1. Follow the existing naming convention
2. Include proper documentation and help text
3. Add error handling and user feedback
4. Make scripts executable with appropriate shebang
5. Update this README with script descriptions

### Best Practices

- Use async/await for API operations
- Include proper error handling
- Provide clear user feedback and progress indicators
- Add command-line argument parsing for complex scripts
- Log important operations
- Include help text and usage examples

## Examples

### Basic Script Template

```python
#!/usr/bin/env python3
"""
Script description here
"""
import asyncio
import sys
from pathlib import Path

async def main():
    """Main script function."""
    try:
        # Script logic here
        print("✅ Script completed successfully")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
```

## Dependencies

Scripts in this directory may require additional dependencies. Common requirements:

- `asyncio` - For async operations
- `subprocess` - For running external commands  
- `pathlib` - For path operations
- `datetime` - For timestamp handling
- `json` - For configuration and data handling

All dependencies should be listed in the main `requirements.txt` file.
