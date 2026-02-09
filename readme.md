# Alert Script V1

## Description

Alert Script V1 is a Python-based log analysis tool that uses AI-powered language models to automatically classify system logs and identify potential security threats. The script analyzes authentication logs from Oracle Linux systems and categorizes each entry as either "Safe" or "Alert" with associated severity levels.

## Features

- **Automated Log Classification**: Uses OpenRouter API with LLM models for intelligent log analysis
- **Security Risk Assessment**: Categorizes logs as Safe or Alert with severity levels (P1-P4)
- **Secure Configuration**: Environment-based API key management
- **Error Handling**: Gracefully handles missing files and permission errors

## Future Scope

The following enhancements are planned for future versions:

- **Multi-File Log Support**: Extend the `logs()` function to read from multiple log files simultaneously, not just `/var/log/secure`
- **Real-Time Monitoring**: Implement continuous log monitoring that checks for new logs every minute or in real-time, rather than reading only the last 10 logs
- **Automated Alert Triggering**: Enhance the `trigger()` function to automatically trigger alerts and create tickets based on log classification and severity levels
- **Alert Integration**: Integration with alerting systems (email, Slack, PagerDuty, etc.) for immediate notification of critical security issues
- **Configurable Severity Thresholds**: Allow users to customize which severity levels trigger automatic alerts and notifications

## Prerequisites

### System Requirements
- Python 3.7 or higher
- Linux/Unix system (for accessing `/var/log/secure`)
- Internet connection (for API calls)

### API Requirements
- OpenRouter API account
- Valid API key for LLM access

### Python Dependencies
```
requests
python-dotenv
```

## Installation

1. **Clone or download the repository**
   ```bash
   cd test
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or manually:
   ```bash
   pip install requests python-dotenv
   ```

3. **Configure environment variables**
   
   Create a `.env` file in the project directory:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the script:
```bash
python AlertScipt_V1.py
```

### Output Format
Each classified log is displayed with the following information:
```
Log: [log entry] | Logcat: [Safe/Alert] | Severity: [safe/p1/p2/p3/p4]
```

### Example Output
```
Safe | Severity: safe | Log: Feb  9 10:23:45 oracle-server sshd[12345]: Accepted password for oraadmin from 192.168.1.100 port 45230 ssh2
Alert | Severity: P1 | Log: Feb  9 10:24:12 oracle-server sshd[12346]: Failed password for invalid user dbtest from 10.0.0.50 port 45231 ssh2
Safe | Severity: safe | Log: Feb  9 10:25:33 oracle-server sshd[12347]: Accepted publickey for oracle from 192.168.1.105 port 45232 ssh2
Safe | Severity: safe | Log: Feb  9 10:26:01 oracle-server sudo: oracle : TTY=pts/0 ; PWD=/home/oracle ; USER=root ; COMMAND=/bin/sqlplus
Alert | Severity: P3 | Log: Feb  9 10:27:15 oracle-server sshd[12348]: Connection closed by 203.0.113.10 port 45233 [preauth]
Alert | Severity: P1 | Log: Feb  9 10:28:42 oracle-server sshd[12349]: Invalid user root from 198.51.100.22 port 45234 ssh2
Safe | Severity: safe | Log: Feb  9 10:29:58 oracle-server sudo: root : TTY=unknown ; PWD=/ ; USER=root ; COMMAND=/sbin/service oracle status
Alert | Severity: P3 | Log: Feb  9 10:30:25 oracle-server sshd[12350]: Accepted password for dbuser from 192.168.1.110 port 45235 ssh2
Safe | Severity: safe | Log: Feb  9 10:31:47 oracle-server sshd[12351]: Disconnected from 203.0.113.15 port 45236 [preauth]
Alert | Severity: P4 | Log: Feb  9 10:32:19 oracle-server su: Successful su for root by oracle
```

## Configuration

### API Settings
- **Provider**: OpenRouter
- **Model**: arcee-ai/trinity-large-preview:free
- **Default Log Source**: `/var/log/secure`

### Severity Levels
- **safe**: No security concerns
- **p1**: Critical security issue
- **p2**: High priority threat
- **p3**: Medium priority threat
- **p4**: Low priority issue



## Security Notes

⚠️ **Important**:
- Never commit the `.env` file to version control
- Keep API keys confidential and rotate if exposed
- Ensure proper file permissions on log files
- Use `.gitignore` to exclude sensitive files
- Consider limiting API key scope to read-only operations


## Project Structure

```
test/
├── AlertScipt_V1.py        # Main script file
├── readme.md               # This documentation
├── .env                    # Environment variables (not in git)
└── requirements.txt        # Python package dependencies
```

## Functions

### `logs()`
Reads the last 10 lines from `/var/log/secure` or returns sample Oracle Linux logs for testing.

### `LLMAnalyser(s_log)`
Sends a log entry to the OpenRouter API for classification. Returns:
- `logcat`: "Safe" or "Alert"
- `sev`: Severity level (safe, P1, P2, P3, P4)

### `trigger(log)`
Classifies a log entry and prints it with its category and severity level.

### `main()`
Main execution function that reads logs and classifies each entry, printing results or trigger alerts.

## Requirements File

Create a `requirements.txt` file:
```
requests>=2.28.0
python-dotenv>=0.20.0
```

## License

Provided as-is for security monitoring and analysis purposes.

