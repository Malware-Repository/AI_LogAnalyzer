import requests
import json
from dotenv import load_dotenv
import os



# Access API key
load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')



# Fuction to read the last 10 logs of /var/log/secure log file and return the last 10 logs as a list.
# We can also modify this fuction to read Logs from any other Log file or also implement to read logs of every minute or so and then pass it to LLMAnalyser function to classify the logs and then trigger alerts based on the classification.
def logs():

    try:
        with open('/var/log/secure', 'r') as file: 
            lines = file.readlines() [-10:]
    except FileNotFoundError:
        lines = ["Error: /var/log/secure file not found"]
    except PermissionError:
        lines = ["Error: Permission denied to read /var/log/secure"]

    return(lines)



# LLM Analyser function to classify logs using LLM
def LLMAnalyser(s_log= "Feb 10 15:45:21 ubuntu-lts sshd[47345]: Accepted password for user1 from 192.168.1.10 port 35180 ssh2"):

    system_msg = (
        "You are a classifier. Respond ONLY with a single JSON object and nothing else. "
        "The JSON must contain exactly two keys: 'logcat' and 'sev'. "
        "- 'logcat' must be either 'Safe' or 'Alert'. "
        "- If 'logcat' is 'Safe', then 'sev' must be 'safe'. "
        "- If 'logcat' is 'Alert', then 'sev' must be one of 'P1','P2','P3','P4'."
    )

    user_msg = f"Classify the following log and return only the JSON object as specified.\n\nLog:\n{s_log}"


    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": "Bearer " + str(api_key),
            "Content-Type": "application/json",
        },

        data=json.dumps(
            {
                "model": "arcee-ai/trinity-large-preview:free",
                "messages": 
                    [
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg}
                    ],
                #"reasoning": {"enabled": False}
            }
        )
    )

    # Extract the assistant message.
    response = response.json()
    assistant_text = response['choices'][0]['message']['content']
    parsed = json.loads(assistant_text)

    logcat = parsed['logcat']
    sev = parsed['sev']  
    return logcat, sev # Return log category and severity


# Function to print logs with their classification and severity. 
# We can also modify this function to trigger alerts or create tickets based on the classification and severity of the logs.
def trigger(log):
    logcat, sev = LLMAnalyser(log)
    print(f"{logcat} | Severity: {sev} | Log: {log.strip()}")


    

# Main function to read logs and classify them using LLMAnalyser.
def main():

    log_lines = logs()
    for log in log_lines:
        trigger(log)
        
        


main()#          main()