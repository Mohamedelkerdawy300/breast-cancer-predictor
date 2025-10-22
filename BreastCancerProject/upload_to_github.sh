#!/bin/bash

echo "========================================"
echo "GitHub Upload Helper"
echo "========================================"
echo ""

echo "This script will help you upload your project to GitHub."
echo ""
echo "Prerequisites:"
echo "  1. Git installed"
echo "  2. GitHub account created"
echo "  3. Repository created on GitHub"
echo ""

read -p "Press Enter to continue..."

echo ""
echo "[Step 1/5] Initializing Git repository..."
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed."
    echo "Install with: sudo apt-get install git (Linux) or brew install git (Mac)"
    exit 1
fi

git init
echo "✓ Git repository initialized"
echo ""

echo "[Step 2/5] Adding all files..."
git add .
echo "✓ All files staged"
echo ""

echo "[Step 3/5] Creating first commit..."
git commit -m "Initial commit: Breast Cancer Predictor ML App"
echo "✓ Commit created"
echo ""

echo "[Step 4/5] Setting up remote repository..."
echo ""
echo "Please enter your GitHub repository URL"
echo "Example: https://github.com/username/breast-cancer-predictor.git"
echo ""
read -p "GitHub Repository URL: " REPO_URL

git remote add origin "$REPO_URL"
echo "✓ Remote repository added"
echo ""

echo "[Step 5/5] Pushing to GitHub..."
git branch -M main
echo ""
echo "You will be prompted for your GitHub username and password/token"
echo "Note: If using 2FA, you need a Personal Access Token instead of password"
echo "Create token at: https://github.com/settings/tokens"
echo ""
read -p "Press Enter to continue..."

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "========================================"
    echo "✓ SUCCESS! Your project is now on GitHub!"
    echo "========================================"
    echo ""
    echo "View your repository at:"
    echo "${REPO_URL%.git}"
    echo ""
    echo "Next steps:"
    echo "  1. Visit your repository on GitHub"
    echo "  2. Deploy to Streamlit Cloud (see DEPLOYMENT_GUIDE.md)"
    echo ""
else
    echo ""
    echo "========================================"
    echo "ERROR: Failed to push to GitHub"
    echo "========================================"
    echo ""
    echo "Common solutions:"
    echo "  1. Check your repository URL is correct"
    echo "  2. Verify your GitHub credentials"
    echo "  3. If using 2FA, use a Personal Access Token"
    echo "  4. Check your internet connection"
    echo ""
fi

