# 📤 How to Upload Your Project to GitHub

## Step-by-Step Guide

### Prerequisites
- Git installed on your computer
- GitHub account (create one at https://github.com if you don't have one)

---

## Method 1: Using Command Line (Recommended)

### Step 1: Install Git (if not already installed)

**Windows:**
Download from: https://git-scm.com/download/win

**Mac:**
```bash
brew install git
```

**Linux:**
```bash
sudo apt-get install git
```

### Step 2: Configure Git (First Time Only)

Open terminal/command prompt and run:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Initialize Git Repository

In your project directory (D:\BreastCancerProject):
```bash
# Initialize git
git init

# Add all files to staging
git add .

# Create first commit
git commit -m "Initial commit: Breast Cancer Predictor"
```

### Step 4: Create Repository on GitHub

1. Go to https://github.com
2. Click the **+** button (top right) → **New repository**
3. Fill in:
   - **Repository name**: `breast-cancer-predictor` (or your choice)
   - **Description**: "ML web app to predict breast cancer diagnosis using SVM"
   - **Public** or **Private** (your choice)
   - **DO NOT** check "Initialize with README" (we already have files)
4. Click **Create repository**

### Step 5: Link and Push to GitHub

GitHub will show you commands. Use these (replace USERNAME and REPO):

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Example:**
```bash
git remote add origin https://github.com/john-doe/breast-cancer-predictor.git
git branch -M main
git push -u origin main
```

You'll be prompted for your GitHub credentials.

---

## Method 2: Using GitHub Desktop (Easier for Beginners)

### Step 1: Install GitHub Desktop
Download from: https://desktop.github.com/

### Step 2: Sign In
- Open GitHub Desktop
- Sign in with your GitHub account

### Step 3: Add Your Project
1. Click **File** → **Add Local Repository**
2. Browse to `D:\BreastCancerProject`
3. If prompted "This directory does not appear to be a Git repository", click **Create a repository**

### Step 4: Create Repository
1. Fill in:
   - **Name**: breast-cancer-predictor
   - **Description**: ML web app to predict breast cancer diagnosis
   - **Keep this code private** (optional)
2. Click **Create Repository**

### Step 5: Publish to GitHub
1. Click **Publish repository** button (top)
2. Uncheck "Keep this code private" if you want it public
3. Click **Publish repository**

Done! ✅

---

## Method 3: Using VS Code (If you use VS Code)

### Step 1: Open Project in VS Code
```bash
code D:\BreastCancerProject
```

### Step 2: Initialize Git
1. Click **Source Control** icon (left sidebar)
2. Click **Initialize Repository**

### Step 3: Stage and Commit
1. Click **+** next to "Changes" to stage all files
2. Enter commit message: "Initial commit"
3. Click ✓ checkmark to commit

### Step 4: Publish to GitHub
1. Click **Publish to GitHub** button
2. Choose public or private
3. Select files to include (select all)
4. Click **Publish**

---

## After Uploading - Verify Your Repository

Visit: `https://github.com/YOUR_USERNAME/YOUR_REPO_NAME`

You should see:
- All your project files
- README.md displayed on the main page
- Green "Code" button to clone/download

---

## Important Files to Include

✅ Your repository should have these files:

```
breast-cancer-predictor/
├── .gitignore              # Files to ignore
├── README.md               # Project documentation
├── requirements.txt        # Python dependencies
├── app.py                  # Streamlit app
├── train_model.py          # Training script
├── BreastCancer.csv        # Dataset
├── Dockerfile              # Docker config
├── Procfile               # Heroku config
└── ... (other files)
```

---

## Common Issues & Solutions

### Issue 1: "Permission denied (publickey)"
**Solution:** Use HTTPS instead of SSH, or set up SSH keys
```bash
# Use HTTPS URL instead:
git remote set-url origin https://github.com/USERNAME/REPO.git
```

### Issue 2: "Repository not found"
**Solution:** Check the URL is correct
```bash
# Verify remote URL:
git remote -v
```

### Issue 3: Large files (>100MB)
**Solution:** The model file might be large. You have two options:

**Option A: Don't include the model file (retrain on deployment)**
Already done - it's in `.gitignore`

**Option B: Use Git LFS for large files**
```bash
git lfs install
git lfs track "*.pkl"
git add .gitattributes
git commit -m "Add Git LFS"
```

---

## After Upload - Deploy to Streamlit Cloud

Once on GitHub, deploy easily:

1. Go to https://share.streamlit.io
2. Click **New app**
3. Select your GitHub repository
4. Main file: `app.py`
5. Click **Deploy**

Your app will be live at: `https://your-app.streamlit.app`

---

## Updating Your Repository Later

After making changes:
```bash
# See what changed
git status

# Stage changes
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## Quick Reference Commands

```bash
# Check status
git status

# Add files
git add .                    # Add all files
git add filename.py          # Add specific file

# Commit
git commit -m "Your message"

# Push to GitHub
git push

# Pull latest changes
git pull

# View remote URL
git remote -v

# Change remote URL
git remote set-url origin NEW_URL
```

---

## Making Your Repository Look Professional

### Add a nice README badge:

Add this to the top of your README.md:
```markdown
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.29-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
```

### Add repository topics:
On GitHub, click the ⚙️ settings icon next to "About" and add topics:
- `machine-learning`
- `streamlit`
- `breast-cancer`
- `svm`
- `healthcare`
- `python`

---

## Security Notes

⚠️ **Never commit:**
- API keys
- Passwords
- Personal information
- Large binary files (>100MB)

These are already in your `.gitignore` file.

---

## Need Help?

- GitHub Guides: https://guides.github.com/
- Git Documentation: https://git-scm.com/doc
- GitHub Community: https://github.community/

---

**You're ready to upload! Choose the method that works best for you.** 🚀

