import os
import sys
import subprocess
from dotenv import load_dotenv


def run(cmd):
    try:
        subprocess.run(cmd, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)


def main():
    load_dotenv()

    # tear down any running containers
    result = subprocess.run("docker ps -q", shell=True, check=True, stdout=subprocess.PIPE, text=True)
    for cid in result.stdout.split():
        run(f"docker rm -f {cid}")

    run("docker compose -f docker-compose.yml up -d")
    run("uv run python manage.py makemigrations")
    run("uv run python manage.py migrate")


if __name__ == "__main__":
    main()
