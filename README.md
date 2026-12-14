# Hello Kubernetes — Jenkins CI/CD starter

A small Flask application for GitHub → Jenkins → Docker → GHCR → Minikube.

## 1. Create the GitHub repository

Create a new **public** GitHub repository named `hello-k8s`. Do not initialize it with a README, license, or .gitignore.

Extract this ZIP, open a terminal in the extracted `hello-k8s-jenkins` folder, then run:

```bash
git init
git add .
git commit -m "Initial Hello Kubernetes app"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/hello-k8s.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username.

## 2. Configure GHCR credentials in Jenkins

Create a GitHub Personal Access Token (classic) with `write:packages` and `read:packages`.

In Jenkins → Manage Jenkins → Credentials → System → Global credentials → Add Credentials:
- Kind: Username with password
- Username: your GitHub username
- Password: the PAT
- ID: `ghcr-credentials`

Never commit the token to GitHub. After the first successful push, make the GHCR package public for this starter project. If it stays private, Kubernetes needs an imagePullSecret.

## 3. Edit the Jenkinsfile

Replace `YOUR_GITHUB_USERNAME` in `IMAGE_NAME` with your lowercase GitHub username, then:

```bash
git add Jenkinsfile
git commit -m "Set container image name"
git push
```

## 4. Create the Jenkins job

Jenkins → New Item → `hello-k8s` → Pipeline.

Under Pipeline:
- Definition: Pipeline script from SCM
- SCM: Git
- Repository URL: `https://github.com/YOUR_GITHUB_USERNAME/hello-k8s.git`
- Branch: `*/main`
- Script Path: `Jenkinsfile`

Save and build. For a private repo, configure a separate GitHub read credential for SCM checkout.

## 5. Verify deployment

On Server A:

```bash
kubectl get pods,svc -n jenkins-deploy
kubectl rollout status deployment/hello-k8s -n jenkins-deploy
minikube service hello-k8s -n jenkins-deploy --url
```

The service is NodePort and intended for private-network testing only. Do not expose it publicly without deliberate ingress and access controls.

## Prerequisites

Jenkins must have Docker access and a kubeconfig with permission to manage resources in `jenkins-deploy`. Configure and test Kubernetes access before running the deployment stage.
