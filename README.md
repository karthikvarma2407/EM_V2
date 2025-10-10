# MDM Level Prediction System

A comprehensive AI-powered Medical Decision Making (MDM) level prediction system built around AMA 2023 guidelines, using GPT-5 (LLM) with a feedback loop, modern UI, and database storage for continuous improvement.

## 🚀 Features

- **AI-Powered MDM Prediction**: Uses GPT-5 to predict MDM levels based on AMA 2023 guidelines
- **Human-in-the-Loop Validation**: Expert validation portal for continuous improvement
- **Feedback Loop System**: Automated retraining and prompt optimization
- **Modern Web Interface**: React + Tailwind CSS frontend with responsive design
- **RESTful API**: FastAPI backend with comprehensive endpoints
- **Database Storage**: PostgreSQL with SQLAlchemy ORM
- **Medical Text Processing**: Advanced preprocessing with PHI removal and medical abbreviation normalization
- **Batch Processing**: Support for Excel/CSV file uploads and batch processing
- **Real-time Analytics**: Dashboard with performance metrics and validation trends

## 🏗️ Architecture

### Backend (FastAPI)
- **API Layer**: RESTful endpoints for patient management, MDM prediction, and feedback
- **Service Layer**: Core MDM prediction logic and LLM integration
- **Data Layer**: SQLAlchemy models with PostgreSQL database
- **Processing**: Medical text preprocessing and validation

### Frontend (React)
- **Dashboard**: System overview and key metrics
- **Patient Management**: File upload and patient data viewing
- **Validation Portal**: Human expert validation interface
- **Analytics**: Performance monitoring and feedback analysis

### Database Schema
- **Patients**: Patient encounter data and medical records
- **MDM Predictions**: AI-generated predictions with justifications
- **Feedback**: Human validation and corrections
- **Prompt Templates**: Versioned prompt management

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Primary database
- **OpenAI GPT-5**: LLM for MDM prediction
- **Pandas**: Data processing and Excel/CSV handling
- **Alembic**: Database migrations

### Frontend
- **React 18**: Modern React with hooks
- **Tailwind CSS**: Utility-first CSS framework
- **React Router**: Client-side routing
- **React Query**: Server state management
- **Heroicons**: Beautiful SVG icons

### Infrastructure
- **Docker**: Containerization
- **Redis**: Background task queue (Celery)
- **Nginx**: Reverse proxy and static file serving

## 📋 Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Redis 6+
- OpenAI API key

## 🚀 Quick Start

### 1. Clone and Setup Environment

```bash
# Clone the repository
git clone <repository-url>
cd EM_V2

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
# Copy environment template
cp env.example .env

# Edit .env with your configuration
# - Database connection string
# - OpenAI API key
# - Redis connection
# - Other settings
```

### 3. Database Setup

```bash
# Install PostgreSQL and create database
createdb mdm_prediction_db

# Run database migrations
alembic upgrade head
```

### 4. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 5. Backend Setup

```bash
# In the root directory (with venv activated)
# Start the FastAPI server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📁 Project Structure

```
EM_V2/
├── app/                          # Backend application
│   ├── api/                     # API endpoints
│   │   └── v1/
│   │       └── endpoints/       # Route handlers
│   ├── core/                    # Core configuration
│   ├── models/                  # Database models
│   ├── schemas/                 # Pydantic schemas
│   ├── services/                # Business logic
│   └── utils/                   # Utility functions
├── frontend/                    # React frontend
│   ├── src/
│   │   ├── components/          # Reusable components
│   │   ├── pages/               # Page components
│   │   ├── services/            # API services
│   │   └── hooks/               # Custom React hooks
│   └── public/                  # Static assets
├── alembic/                     # Database migrations
├── tests/                       # Test suite
├── requirements.txt             # Python dependencies
└── README.md                   # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:password@localhost:5432/mdm_prediction_db` |
| `OPENAI_API_KEY` | OpenAI API key for GPT-5 | Required |
| `OPENAI_MODEL` | OpenAI model to use | `gpt-4` |
| `REDIS_URL` | Redis connection string | `redis://localhost:6379/0` |
| `SECRET_KEY` | Application secret key | Required |
| `DEBUG` | Debug mode | `True` |

### Database Configuration

The system uses PostgreSQL with the following main tables:
- `patients`: Patient encounter data
- `mdm_predictions`: AI-generated MDM predictions
- `feedback`: Human validation feedback
- `prompt_templates`: Versioned prompt management

## 📊 API Endpoints

### Patients
- `POST /api/v1/patients/upload` - Upload patient data file
- `GET /api/v1/patients/` - List patients
- `GET /api/v1/patients/{id}` - Get patient details
- `POST /api/v1/patients/{id}/feedback` - Submit validation feedback

### MDM Predictions
- `POST /api/v1/mdm/predict` - Generate MDM prediction
- `GET /api/v1/mdm/predictions/{id}` - Get prediction details
- `PUT /api/v1/mdm/predictions/{id}` - Update prediction

### Analytics
- `GET /api/v1/analytics/dashboard` - Dashboard metrics
- `GET /api/v1/analytics/trends` - Performance trends
- `GET /api/v1/analytics/discrepancies` - Common discrepancies

## 🔄 Feedback Loop Process

1. **Data Upload**: Patient data uploaded via Excel/CSV
2. **AI Prediction**: GPT-5 generates MDM predictions
3. **Human Validation**: Medical experts review and correct predictions
4. **Feedback Collection**: Corrections stored in database
5. **Analysis**: System analyzes common discrepancies
6. **Prompt Optimization**: Prompt templates updated based on feedback
7. **Retraining**: System improves accuracy over time

## 📈 Performance Metrics

- **Accuracy Rate**: Target ≥98% human agreement
- **Response Time**: Average <3 seconds per prediction
- **Throughput**: Support for batch processing
- **Validation Rate**: Track human validation completion

## 🧪 Testing

```bash
# Run backend tests
pytest

# Run frontend tests
cd frontend
npm test

# Run integration tests
pytest tests/integration/
```

## 🚀 Deployment

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build individual containers
docker build -t mdm-backend .
docker build -t mdm-frontend ./frontend
```

### Production Considerations

- Use production-grade PostgreSQL instance
- Implement proper authentication and authorization
- Set up monitoring and logging
- Configure HTTPS and security headers
- Implement rate limiting and API key management
- Set up automated backups

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the GitHub repository
- Contact the development team
- Check the documentation

## 🔮 Roadmap

- [ ] Integration with additional LLM providers
- [ ] Advanced medical text processing with MedSpacy
- [ ] Real-time collaboration features
- [ ] Mobile application
- [ ] Advanced analytics and reporting
- [ ] Integration with EHR systems
- [ ] Automated compliance reporting

## 📚 References

- [AMA 2023 MDM Guidelines](https://www.ama-assn.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://reactjs.org/)
- [Tailwind CSS 

Subject: A Heartfelt Goodbye ✨

Dear All,

When I first received the offer from Primera, it came at the very last moment. I had other plans at the time, but destiny had its own way of guiding me — and looking back today, I can confidently say that joining Primera was one of the best decisions I’ve ever made.

In just a span of one and a half years, I’ve grown tremendously — both professionally and personally. I’ve learned so much in every aspect of life and I genuinely feel I’ve become a better version of myself. For that, I’m deeply grateful to each and every one of you who has been a part of this journey.

Working on the various projects here has been nothing short of transformative. From collaborating with brilliant minds to solving challenging problems, every project has taught me something new. A special mention goes to Krishna, from whom I’ve learned invaluable lessons about leadership, problem-solving, and team spirit. Each experience, whether stressful or smooth, has been incredibly rewarding and has shaped me into who I am today.

More than just work, what I’ll cherish the most are the friendships I’ve built here — friendships that I know will last a lifetime. Each one of you has played an important role in my journey, and the moments we shared will always hold a special place in my heart.

There have been countless good moments and a few tough ones too, but I believe every experience — good or bad — carries a lesson. Primera has taught me so much: friendship, leadership, resilience, handling pressure, and above all, the power of teamwork.

As I move on to the next chapter of my career, I carry with me all the memories, lessons, and bonds we’ve built together. I will truly miss you all, and I want you to know that I’ll remember each and every one of you.

Please feel free to stay in touch — you can reach me anytime at 9032805037.

Thank you once again for the support, the encouragement, and for simply being such a wonderful part of this journey. I’ll forever cherish every moment I’ve spent here.

Wishing you all continued success and happiness ahead.

Warm regards,
[Your Name]






