# hello-k8s-jenkins

A small Flask app for the GitHub → Jenkins → Docker Hub → Minikube demo.

## Image

`docker.io/saurabhkumbhar7/hello-k8s`

## Jenkins setup

1. Push this repository to GitHub.
2. In Jenkins, install **Pipeline**, **Git**, and **Docker Pipeline** plugins.
3. Add a Jenkins credential:
   - Kind: Username with password
   - Username: `saurabhkumbhar7`
   - Password: Docker Hub access token with read/write permission
   - ID: `dockerhub-credentials`
4. Create a Pipeline job using **Pipeline script from SCM**, Git, and this repository URL.
5. Set Script Path to `Jenkinsfile`.

The Jenkins agent must have Docker access and a working `kubectl` context authorized to deploy into the `hello-k8s` namespace. Configure that access before running the deployment stage.

## Verify after deployment

```bash
kubectl get pods -n hello-k8s
kubectl get svc -n hello-k8s
kubectl port-forward -n hello-k8s svc/hello-k8s 8080:80
```

Then open `http://127.0.0.1:8080`.

## Important

The Docker Hub repository should exist and be public, or Kubernetes will need an imagePullSecret. Do not commit Docker Hub tokens or kubeconfig credentials.
