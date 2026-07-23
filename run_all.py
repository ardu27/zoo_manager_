import subprocess
import time
import sys

def run_service(name, path, port):
    print(f"Starting {name} on port {port}...")
    return subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", str(port)],
        cwd=path
    )

if __name__ == "__main__":
    services = [
        ("ZooCatalog", "./ZooCatalog", 9000),
        ("Notification", "./Notification", 8001),
        ("IAM", "./IAM", 8002),
        ("Reporting", "./Reporting", 8003),
        ("API Gateway", "./api_gateway", 8000),
    ]

    processes = []
    try:
        for name, path, port in services:
            processes.append(run_service(name, path, port))
            time.sleep(1) # Wait a bit between starts
        
        print("\nAll microservices are running!")
        print("Press Ctrl+C to stop all services.\n")
        
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping all services...")
        for p in processes:
            p.terminate()
        print("Done.")
