# minimum agent loop
import json, subprocess
# define what the model is allowed to do
TOOLS = [
    {
        "name": "get_pod_logs",
        "description": "fetch last n lines of logs from a pod",
        "input_schema": {
            "type": "object",
            "properties": {
                "pod_name": {"type": "string", "description": "name of the pod"},
                "namespace": {"type": "string", "description": "namespace of the pod"},
                "lines": {"type": "integer", "description": "number of lines to fetch", "default": 100}
            },
            "required": ["pod_name", "namespace", "lines"]
        }
    }
]

# Real Implimentation. Read only  on purpose.
def get_pod_logs(pod_name, namespace, lines=100):
    return subprocess.run(
        ["kubectl", "logs", pod_name, "-n", namespace, "--tail", str(lines)],
        capture_output=True,
        text=True,
        timeout=30
    ).stdout

# 3. The agent loop
def agent_loop(user_message, max_iterations=5):
    iteration = 0
    while iteration < max_iterations:
        iteration += 1
        # Here you would normally call the model to get a response based on the user_message and TOOLS
        # For demonstration, we will just print the user_message and break the loop
        print(f"Iteration {iteration}: User message: {user_message}")
        # Simulate a response from the model (in reality, you would call the model here)
        model_response = "Simulated model response"
        print(f"Model response: {model_response}")
        # Break the loop for demonstration purposes
        break