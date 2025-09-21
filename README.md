# AIMODELWIKI 🚀

**Your comprehensive guide to AI models and technologies**

AIMODELWIKI is a modern web application built with FastAPI that helps users discover, compare, and get intelligent recommendations for AI models based on their specific tasks and requirements.

## ✨ Features

### 🔍 AI-Powered Search & Recommendations
- **Intelligent Search**: Describe your task in plain English and get smart recommendations
- **Open Source AI**: Uses free, open-source models for search functionality (no API keys required)
- **Relevance Scoring**: Advanced algorithm that matches models to your specific needs
- **Cost Estimation**: Get pricing estimates for different AI models

### 🔄 Real-Time Data Updates
- **Automated Discovery**: Automatically discovers new AI models every 2 hours
- **Live Provider Integration**: Real-time scraping from OpenAI, Anthropic, Google, Hugging Face, and more
- **News Monitoring**: Continuous monitoring of AI news sources and RSS feeds
- **Webhook Support**: Real-time notifications for new models and updates

### 📊 Model Discovery
- **Trending Models**: See what's popular in the AI community
- **Detailed Information**: Comprehensive model details including capabilities, pricing, and limits
- **Category Filtering**: Browse models by category (text, image, multimodal, etc.)
- **Provider Information**: Learn about different AI model providers

### 👥 Community Features
- **Ratings & Reviews**: Rate AI models and read community feedback
- **Comments & Discussions**: Share experiences and get help from other users
- **Helpful Voting**: Mark useful comments to help the community

### 📰 Latest News
- **AI Industry News**: Stay updated with the latest AI model releases
- **Featured Articles**: Important updates and announcements
- **Model-Specific News**: News related to specific AI models

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite (easily configurable for PostgreSQL)
- **Frontend**: HTML5, Bootstrap 5, JavaScript
- **AI/ML**: 
  - Sentence Transformers (all-MiniLM-L6-v2)
  - scikit-learn for similarity calculations
  - No external API dependencies for recommendations

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone or download the project**
   ```bash
   cd aimodelwiki
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Seed the database with sample data**
   ```bash
   python seed_data.py
   ```

4. **Start the application**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000` to see the application in action!

## 📁 Project Structure

```
aimodelwiki/
├── app/
│   ├── core/           # Configuration and database setup
│   ├── models/         # Database models and Pydantic schemas
│   ├── routers/        # API endpoints
│   ├── services/       # Business logic (recommendation engine)
│   └── main.py         # FastAPI application
├── static/             # CSS and JavaScript files
├── templates/          # HTML templates
├── requirements.txt    # Python dependencies
├── seed_data.py       # Database seeding script
└── README.md          # This file
```

## 🔧 Configuration

The application uses environment variables for configuration. Create a `.env` file in the root directory:

```env
# Database
DATABASE_URL=sqlite:///./aimodelwiki.db

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# AI Models
SENTENCE_TRANSFORMER_MODEL=all-MiniLM-L6-v2
```

## 📚 API Documentation

Once the application is running, you can access:

- **Interactive API Docs**: `http://localhost:8000/api/docs`
- **ReDoc Documentation**: `http://localhost:8000/api/redoc`

### Key API Endpoints

#### Core Endpoints
- `GET /api/ai-models/` - List all AI models
- `GET /api/ai-models/search/recommend` - Search and recommend models
- `GET /api/ai-models/trending/` - Get trending models
- `POST /api/ratings/` - Submit a rating
- `POST /api/comments/` - Add a comment
- `GET /api/news/` - Get news articles

#### Real-Time Management
- `POST /api/admin/discovery/run` - Manually trigger discovery cycle
- `GET /api/admin/discovery/status` - Check discovery system status
- `GET /api/admin/stats` - Get system statistics
- `POST /api/webhooks/register` - Register webhook for notifications
- `GET /api/webhooks/list` - List registered webhooks

## 🎯 Usage Examples

### Search for AI Models
1. Go to the homepage
2. Enter your task description (e.g., "I need to generate blog posts for my website")
3. Get intelligent recommendations with relevance scores and cost estimates

### Rate and Review Models
1. Navigate to a model's detail page
2. Submit ratings for different aspects (performance, ease of use, value)
3. Write detailed reviews to help other users

### Stay Updated
1. Check the "Trending" page for popular models
2. Read the latest AI news and updates
3. Discover new model releases and industry developments

## 🔮 AI Recommendation Engine

The recommendation system uses several techniques:

1. **Semantic Search**: Sentence transformers to understand query intent
2. **Capability Matching**: Maps user tasks to model capabilities
3. **Community Signals**: Incorporates ratings and popularity
4. **Cost Analysis**: Provides pricing estimates for different use cases

## 🤝 Contributing

We welcome contributions! Here are some ways you can help:

1. **Add New Models**: Submit information about new AI models
2. **Improve Recommendations**: Enhance the recommendation algorithm
3. **UI/UX Improvements**: Make the interface more user-friendly
4. **Bug Reports**: Help us identify and fix issues
5. **Documentation**: Improve guides and documentation

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the API documentation at `/api/docs`
2. Review the sample data in `seed_data.py`
3. Ensure all dependencies are installed correctly
4. Check the application logs for error messages

## 🔄 Real-Time System

AIMODELWIKI includes a comprehensive real-time data discovery system:

- **Automated Updates**: Discovers new AI models every 2 hours
- **Multi-Source Integration**: Scrapes OpenAI, Anthropic, Google, Hugging Face, and more
- **News Monitoring**: Tracks AI industry news and announcements
- **Webhook Support**: Real-time notifications for integrations
- **Smart Trending**: Algorithm-based trending model identification

For detailed information about the real-time system, see [REALTIME_SYSTEM.md](REALTIME_SYSTEM.md).

## 🚀 Future Enhancements

- **User Authentication**: User accounts and personalized recommendations
- **Advanced Analytics**: Usage statistics and model performance tracking
- **API Integrations**: Direct integration with AI model APIs
- **Mobile App**: Native mobile applications
- **Advanced Filtering**: More sophisticated search and filter options
- **Machine Learning Recommendations**: AI-powered model suggestions

---

**Happy AI Model Discovery! 🎉**

Built with ❤️ using FastAPI and modern web technologies.
