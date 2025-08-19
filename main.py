import subprocess, os, json

with open("repos.json") as source:
    repos = json.load(source)["repos"]

for repo in repos:
    subprocess.run(["git","clone", "--mirror", repo["source"], "temp"])
    os.chdir("temp")
    subprocess.run(["git", "remote", "set-url", "origin", repo["target"]])
    subprocess.run(["git", "push", "--mirror"])
    os.chdir("..")
    for file in os.listdir("temp"):
        file_path = os.path.join("temp", file)
        if os.path.isfile(file_path):  # Check if it's a file
            os.remove(file_path)