# 🚀 Deployment Guide - Breast Cancer Predictor

## Table of Contents
1. [Local Deployment](#1-local-deployment-easiest)
2. [Streamlit Cloud Deployment](#2-streamlit-cloud-free--recommended)
3. [Heroku Deployment](#3-heroku-deployment)
4. [Docker Deployment](#4-docker-deployment)
5. [AWS/Azure/GCP Deployment](#5-cloud-platforms)

---

## 1. Local Deployment (Easiest)

### Prerequisites
- Python 3.8 or higher installed
- Git (optional)

### Steps:

**Step 1: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 2: Train the Model**
```bash
python train_model.py
```
This creates `breast_cancer_model.pkl` (required for the app to work)

**Step 3: Run the App**
```bash
streamlit run app.py
```

**Step 4: Access the App**
- The app will automatically open in your browser at: `http://localhost:8501`
- If it doesn't open automatically, manually navigate to that URL

**To Stop the App:**
- Press `Ctrl+C` in the terminal

---

## 2. Streamlit Cloud (Free & Recommended)

This is the **easiest cloud deployment** option and it's **completely free**!

### Prerequisites
- GitHub account
- Your code in a GitHub repository

### Steps:

**Step 1: Push Code to GitHub**
```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Breast Cancer Predictor"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

**Step 2: Deploy on Streamlit Cloud**
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Sign in with your GitHub account
4. Select:
   - Repository: `YOUR_USERNAME/YOUR_REPO_NAME`
   - Branch: `main`
   - Main file path: `app.py`
5. Click "Deploy"

**Step 3: Wait for Deployment**
- Streamlit will automatically install dependencies from `requirements.txt`
- It will run `train_model.py` during deployment (you may need to add this to startup)
- Your app will be live at: `https://YOUR_APP_NAME.streamlit.app`

### Important: Add Startup Script

Create a file called `streamlit_startup.sh`:
```bash
#!/bin/bash
python train_model.py
streamlit run app.py
```

Or modify your app to train the model on first run if the pickle file doesn't exist.

---

## 3. Heroku Deployment

### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed

### Steps:

**Step 1: Install Heroku CLI**
Download from: https://devcenter.heroku.com/articles/heroku-cli

**Step 2: Create Additional Files**

Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@domain.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = $PORT\n\
" > ~/.streamlit/config.toml
```

Create `Procfile`:
```
web: sh setup.sh && python train_model.py && streamlit run app.py
```

**Step 3: Deploy to Heroku**
```bash
# Login to Heroku
heroku login

# Create a new Heroku app
heroku create your-app-name

# Push to Heroku
git push heroku main

# Open your app
heroku open
```

Your app will be live at: `https://your-app-name.herokuapp.com`

---

## 4. Docker Deployment

### Prerequisites
- Docker installed on your machine

### Steps:

**Step 1: Build Docker Image**
```bash
docker build -t breast-cancer-predictor .
```

**Step 2: Run Docker Container**
```bash
docker run -p 8501:8501 breast-cancer-predictor
```

**Step 3: Access the App**
Open browser to: `http://localhost:8501`

### Push to Docker Hub (Optional)
```bash
# Login to Docker Hub
docker login

# Tag image
docker tag breast-cancer-predictor YOUR_USERNAME/breast-cancer-predictor

# Push to Docker Hub
docker push YOUR_USERNAME/breast-cancer-predictor
```

### Deploy on Cloud with Docker

**AWS ECS:**
```bash
# Push image to Amazon ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com

docker tag breast-cancer-predictor:latest YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/breast-cancer-predictor:latest

docker push YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/breast-cancer-predictor:latest
```

---

## 5. Cloud Platforms

### AWS (Amazon Web Services)

**Option A: AWS EC2**
1. Launch an EC2 instance (Ubuntu recommended)
2. SSH into the instance
3. Install Python and dependencies
4. Clone your repository
5. Run the app with `streamlit run app.py --server.port 80`
6. Configure security groups to allow HTTP traffic

**Option B: AWS Elastic Beanstalk**
1. Install EB CLI: `pip install awsebcli`
2. Initialize: `eb init -p python-3.11 breast-cancer-app`
3. Create environment: `eb create breast-cancer-env`
4. Deploy: `eb deploy`

### Google Cloud Platform

**Option: Google Cloud Run**
```bash
# Build and deploy
gcloud run deploy breast-cancer-predictor \
    --source . \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated
```

### Microsoft Azure

**Option: Azure App Service**
1. Create App Service in Azure Portal
2. Configure deployment from GitHub
3. Set startup command: `python train_model.py && streamlit run app.py --server.port 8000 --server.address 0.0.0.0`

---

## 📝 Deployment Checklist

Before deploying, ensure:

- [ ] `requirements.txt` is complete and up-to-date
- [ ] `BreastCancer.csv` is included in the repository
- [ ] Model training script (`train_model.py`) runs successfully
- [ ] App runs locally without errors
- [ ] All sensitive data/credentials are removed
- [ ] README.md is updated with deployment URL
- [ ] Disclaimer about medical advice is visible

---

## 🔧 Troubleshooting

### Common Issues:

**1. "Model not found" error**
- Solution: Make sure `train_model.py` runs before `app.py`
- For cloud deployments, add model training to startup script

**2. Memory errors during deployment**
- Solution: Reduce model complexity or upgrade to paid tier
- Consider saving a pre-trained model in the repository

**3. Port conflicts**
- Solution: Ensure the correct port is specified for your platform
- Streamlit default: 8501
- Heroku: Use `$PORT` environment variable

**4. CSV file not found**
- Solution: Ensure `BreastCancer.csv` is in the same directory as scripts
- Check file paths are relative, not absolute

**5. Slow startup times**
- Solution: Pre-train the model and commit `breast_cancer_model.pkl` to repository
- Add caching decorators to expensive operations

---

## 💡 Recommendations

**For Quick Demo/Testing:**
→ Use **Local Deployment** or **Streamlit Cloud**

**For Production Use:**
→ Use **AWS/GCP/Azure** with proper monitoring and security

**For Portability:**
→ Use **Docker** deployment

**For Free Hosting:**
→ Use **Streamlit Cloud** (easiest) or **Heroku Free Tier**

---

## 🎯 Next Steps After Deployment

1. **Test the deployed app** thoroughly
2. **Share the URL** with stakeholders
3. **Monitor usage** and performance
4. **Gather feedback** for improvements
5. **Set up analytics** (optional)
6. **Configure custom domain** (optional)

---

## 📞 Support

If you encounter issues:
- Check Streamlit docs: https://docs.streamlit.io/
- Check deployment platform's documentation
- Review error logs in the deployment platform

---

**Happy Deploying! 🚀**

