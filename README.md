# 🎯 AWS Serverless Attendance System

[![AWS](https://img.shields.io/badge/AWS-Serverless-orange?style=flat-square&logo=amazon-aws)](https://aws.amazon.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)](https://www.python.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow?style=flat-square&logo=javascript)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

> Enterprise-grade face recognition-based attendance system built entirely on AWS serverless architecture. Zero server management, auto-scaling, and 95%+ face matching accuracy.

[🚀 Live Demo](https://d35gsvayr6t8ec.cloudfront.net) | [📖 Documentation](./docs/)

---

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Technology Stack](#-technology-stack)
- [Getting Started](#-getting-started)
- [Cost Analysis](#-cost-analysis)
- [Screenshots](#-screenshots)
- [Deployment](#-deployment)
- [API Documentation](#-api-documentation)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- 🤖 **AI-Powered Face Recognition** - AWS Rekognition with 95%+ accuracy
- ⚡ **Real-time Processing** - Sub-3-second attendance logging
- 📊 **Live Dashboard** - Real-time analytics with search/filter/export
- 🔒 **Secure & Private** - HTTPS, IAM roles, encrypted data at rest
- 📱 **Mobile Responsive** - Works on desktop, tablet, and mobile browsers
- 🌐 **Global CDN** - CloudFront distribution for fast worldwide access
- 💰 **Cost-Effective** - $0 first year (Free Tier), ~$17/month after
- 📈 **Scalable** - Handles 10,000+ employees without code changes
- 🎨 **Professional UI** - Enterprise-grade design with dark theme
- 📤 **Export Data** - Download attendance records as CSV

---

### High-Level Flow

User Browser → CloudFront → S3 Static Website
↓
Camera Capture → Cognito Identity Pool → S3 Upload
↓
S3 Event → Lambda (MatchAndLog) → Rekognition Face Match
↓
DynamoDB (Log Attendance) ← API Gateway ← Dashboard


### AWS Services Used

| Service | Purpose | Configuration |
|---------|---------|---------------|
| **S3** | Storage for frontend, photos, uploads | 3 buckets, CORS enabled |
| **CloudFront** | HTTPS CDN for global distribution | Single distribution, all edge locations |
| **Cognito** | Identity pool for secure S3 uploads | Unauthenticated access enabled |
| **Lambda** | Serverless compute for business logic | 3 functions (Python 3.13, 512MB) |
| **Rekognition** | AI face detection and matching | Collection: "attendance-faces" |
| **DynamoDB** | NoSQL database for employees & logs | 2 tables, on-demand capacity |
| **API Gateway** | REST API for dashboard queries | Single GET endpoint |
| **IAM** | Security and access control | Least-privilege roles |

---

## 🛠 Technology Stack

### Frontend
- **HTML5/CSS3** - Structure and styling (5,000+ lines)
- **JavaScript ES6+** - Business logic, camera handling
- **AWS SDK v2** - S3 uploads, Cognito authentication
- **WebRTC API** - Camera access and video streaming

### Backend
- **AWS Lambda** - Python 3.13 runtime
- **Boto3** - AWS SDK for Python
- **DynamoDB** - NoSQL database (On-Demand)
- **Rekognition** - Face detection & matching APIs

### DevOps
- **CloudFormation** - Infrastructure as Code (IaC)
- **GitHub Actions** - CI/CD pipeline (optional)
- **AWS CLI** - Deployment automation

---

## 🚀 Getting Started

### Prerequisites

- AWS Account with admin access
- AWS CLI installed and configured
- Basic knowledge of AWS services
- Modern web browser (Chrome, Firefox, Safari)

### Quick Setup (15 minutes)

1. **Clone the repository**
git clone https://github.com/kbpr25/aws-serverless-attendance-system.git
cd aws-serverless-attendance-system

2. **Configure AWS credentials**
aws configure
Enter your AWS Access Key ID, Secret Key, Region (ap-south-1)

3. **Run automated setup**
chmod +x scripts/deploy.sh
./scripts/deploy.sh

4. **Upload employee photos**
aws s3 cp employee_photos/ s3://attendance-employee-photos/ --recursive

5. **Index faces in Rekognition**
chmod +x scripts/setup-rekognition.sh
./scripts/setup-rekognition.sh

6. **Access the application**
- Open the CloudFront URL provided in deployment output
- Start marking attendance!

---

## 💰 Cost Analysis

### Monthly Cost Breakdown (100 Employees)

| Service | Free Tier (12 months) | After Free Tier |
|---------|----------------------|-----------------|
| Amazon S3 | ✅ $0.00 | $0.30 |
| AWS Lambda | ✅ $0.00 | $0.11 |
| Amazon Rekognition | ⚠️ $7.50 (5K free) | $12.50 |
| Amazon DynamoDB | ✅ $0.00 | $0.27 |
| Amazon CloudFront | ✅ $0.00 | $4.27 |
| API Gateway | ✅ $0.00 | $0.05 |
| Amazon Cognito | ✅ $0.00 | $0.00 |
| **TOTAL** | **~$7.50/month** | **~$17.48/month** |

**Per Employee Cost**: $0.175/month  
**Per Check-In Cost**: $0.0014  

**💡 Optimization Potential**: Can reduce to $9-12/month with caching strategies.

---

## 🗄️ Database Schema

### Employees Table (DynamoDB)

{
"EmployeeID": "EMP001", // Partition Key
"Name": "Rahul Kumar",
"Department": "Engineering",
"Email": "rahul@company.com",
"Phone": "+91-9876543210",
"JoinDate": "2025-01-15"
}

### AttendanceLog Table (DynamoDB)

{
"LogID": "LOG-a3f2b8c1", // Partition Key
"Timestamp": "2025-11-12T10:30:00Z", // Sort Key
"EmployeeID": "EMP001",
"Name": "Rahul Kumar",
"Department": "Engineering",
"Status": "CheckIn",
"Confidence": 98.5,
"ImageKey": "attendance_1729585800_abc.jpg"
}

---

## 🔧 Configuration

### Environment Variables

Update these values in `frontend/index.html`:

const CONFIG = {
aws: {
region: 'ap-south-1',
identityPoolId: 'ap-south-1:YOUR_IDENTITY_POOL_ID',
bucketName: 'YOUR_S3_BUCKET_NAME',
apiEndpoint: 'https://YOUR_API_ID.execute-api.ap-south-1.amazonaws.com/prod/attendance'
}
};

### Lambda Environment Variables

| Function | Variable | Value |
|----------|----------|-------|
| MatchAndLog | COLLECTION_ID | attendance-faces |
| MatchAndLog | EMPLOYEES_TABLE | Employees |
| MatchAndLog | ATTENDANCE_TABLE | AttendanceLog |

---

## 🧪 Testing

### Manual Testing Checklist

- [ ] Camera access works on desktop/mobile
- [ ] Photo capture and upload to S3
- [ ] Face recognition matches registered employee
- [ ] Attendance logged in DynamoDB
- [ ] Dashboard displays records correctly
- [ ] Search/filter functionality works
- [ ] CSV export downloads correctly

### Sample Test Data

Three sample employees are pre-configured:
- **EMP001**: Rahul Kumar (Engineering)
- **EMP002**: Priya Sharma (Marketing)
- **EMP003**: Amit Patel (Operations)

---

## 🔐 Security Considerations

✅ **Implemented**:
- HTTPS/TLS encryption (CloudFront)
- IAM roles with least-privilege
- Cognito temporary credentials
- S3 bucket policies
- DynamoDB encryption at rest

⚠️ **Recommended for Production**:
- Restrict CORS to specific domain
- Add Cognito User Pool authentication
- Enable AWS WAF rate limiting
- Implement CloudTrail logging
- Add photo liveness detection

---

## 🐛 Troubleshooting

### Camera Not Working
- **Issue**: CORS error or camera access denied
- **Solution**: Ensure HTTPS (CloudFront), check browser permissions

### Upload Failing
- **Issue**: S3 CORS not configured or wrong bucket name
- **Solution**: Verify CORS policy on `YOUR_S3_BUCKET_NAME` bucket

### Face Not Matching
- **Issue**: Face not indexed or low confidence
- **Solution**: Re-index employee photo with better quality image (>720p)

### Dashboard Not Loading
- **Issue**: API Gateway CORS or Lambda timeout
- **Solution**: Enable CORS on API Gateway, increase Lambda timeout to 30sx

---

## 📈 Scalability & Performance

| Metric | Current | Maximum | Bottleneck |
|--------|---------|---------|------------|
| Employees | 100 | 1,000,000+ | None |
| Daily Check-Ins | 500 | 5,000,000+ | None |
| Page Load Time | <2 seconds | N/A | CloudFront cache |
| Face Match Time | 500-800ms | N/A | Rekognition API |
| Dashboard Query | 200-500ms | N/A | DynamoDB |

**Performance Metrics**:
- 99.9% uptime (AWS SLA)
- 95%+ face recognition accuracy
- Sub-3-second end-to-end attendance marking

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🙏 Acknowledgments

- AWS for excellent serverless services
- Rekognition for AI-powered face recognition
- Open-source community for inspiration

---

## 📞 Support

- 📧 Email: bpreddy2525@gmail.com
- 💬 Issues: [GitHub Issues](https://github.com/kbpr25/aws-serverless-attendance-system/issues)
- 📖 Wiki: [GitHub Wiki](https://github.com/kbpr25/aws-serverless-attendance-system/wiki)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=kbpr25/aws-serverless-attendance-system&type=Date)](https://star-history.com/#kbpr25/aws-serverless-attendance-system&Date)

---

**Made with ❤️ using AWS Serverless**

**[Back to Top](#-aws-serverless-attendance-system)**