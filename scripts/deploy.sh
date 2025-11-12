#!/bin/bash

# AWS Serverless Attendance System - Automated Deployment Script
# Author: Your Name
# Date: November 2025

set -e  # Exit on error

echo "=========================================="
echo "AWS Serverless Attendance System Deployment"
echo "=========================================="

# Configuration
REGION="ap-south-1"
STACK_NAME="attendance-system"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check AWS CLI installation
if ! command -v aws &> /dev/null; then
    echo -e "${RED}Error: AWS CLI not found. Please install it first.${NC}"
    exit 1
fi

echo -e "${GREEN}✓ AWS CLI found${NC}"

# Verify AWS credentials
echo "Verifying AWS credentials..."
aws sts get-caller-identity > /dev/null 2>&1 || {
    echo -e "${RED}Error: AWS credentials not configured${NC}"
    exit 1
}
echo -e "${GREEN}✓ AWS credentials verified${NC}"

# Deploy CloudFormation stack
echo "Deploying CloudFormation stack..."
aws cloudformation create-stack \
    --stack-name $STACK_NAME \
    --template-body file://cloudformation/template.yaml \
    --capabilities CAPABILITY_IAM \
    --region $REGION

echo -e "${YELLOW}Waiting for stack creation...${NC}"
aws cloudformation wait stack-create-complete \
    --stack-name $STACK_NAME \
    --region $REGION

echo -e "${GREEN}✓ Stack deployed successfully${NC}"

# Get outputs
echo "Retrieving stack outputs..."
CLOUDFRONT_URL=$(aws cloudformation describe-stacks \
    --stack-name $STACK_NAME \
    --region $REGION \
    --query 'Stacks[0].Outputs[?OutputKey==`CloudFrontURL`].OutputValue' \
    --output text)

echo "=========================================="
echo -e "${GREEN}Deployment Complete!${NC}"
echo "=========================================="
echo "CloudFront URL: $CLOUDFRONT_URL"
echo ""
echo "Next steps:"
echo "1. Upload employee photos to S3"
echo "2. Index faces in Rekognition"
echo "3. Access the application at the URL above"
echo "=========================================="
