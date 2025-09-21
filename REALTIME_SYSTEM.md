# AIMODELWIKI Real-Time Data System

## 🚀 Overview

AIMODELWIKI now includes a comprehensive real-time data discovery system that automatically finds and updates new AI models and news every 2 hours, ensuring users always have access to the latest AI tools and developments.

## 🔄 How It Works

### 1. **Automated Discovery Cycle (Every 2 Hours)**
- **Model Discovery**: Scrapes major AI providers (OpenAI, Anthropic, Google, Hugging Face, Replicate)
- **News Discovery**: Monitors AI news sources and RSS feeds
- **Data Processing**: Validates, categorizes, and stores new information
- **Trending Updates**: Recalculates trending scores based on recent activity

### 2. **Real-Time Sources**
- **API Scraping**: Direct integration with provider APIs (when API keys available)
- **Web Scraping**: Intelligent scraping of provider websites and documentation
- **RSS Feeds**: Monitoring of AI news and announcement feeds
- **Webhook Integration**: Real-time notifications from external services

### 3. **Data Validation & Processing**
- **Duplicate Detection**: Prevents adding the same model multiple times
- **Data Enrichment**: Automatically categorizes models and extracts capabilities
- **Quality Scoring**: Rates models based on provider reputation and features
- **Trending Algorithm**: Calculates popularity based on views, ratings, and recency

## 🛠️ Technical Architecture

### Core Services

1. **DataDiscoveryService** (`app/services/data_discovery_service.py`)
   - Main orchestrator for all discovery operations
   - Manages provider integrations and data processing
   - Handles database updates and notifications

2. **SchedulerService** (`app/services/scheduler_service.py`)
   - Runs discovery cycles every 2 hours
   - Manages background tasks and error handling
   - Provides manual trigger capabilities

3. **APIScraperService** (`app/services/api_scraper_service.py`)
   - Scrapes real-time data from AI providers
   - Handles web scraping and API integrations
   - Extracts structured data from various sources

4. **WebhookService** (`app/services/webhook_service.py`)
   - Manages real-time notifications
   - Supports external integrations
   - Handles webhook registration and delivery

### API Endpoints

#### Admin Endpoints (`/api/admin/`)
- `POST /discovery/run` - Manually trigger discovery cycle
- `GET /discovery/status` - Check discovery system status
- `POST /scheduler/start` - Start automated scheduler
- `POST /scheduler/stop` - Stop automated scheduler
- `GET /stats` - Get system statistics
- `POST /models/refresh/{model_id}` - Refresh specific model data

#### Webhook Endpoints (`/api/webhooks/`)
- `POST /register` - Register webhook endpoint
- `GET /list` - List all registered webhooks
- `DELETE /unregister` - Remove webhook endpoint
- `POST /test` - Test webhook delivery
- `GET /events` - Get available webhook events

## 📊 Data Sources

### AI Model Providers
1. **OpenAI**
   - Models: GPT-4, GPT-3.5, DALL-E, Whisper, Embeddings
   - Source: Platform API and documentation
   - Update Frequency: Real-time API calls

2. **Anthropic**
   - Models: Claude 3, Claude 2, Claude Instant
   - Source: API and website scraping
   - Update Frequency: Daily

3. **Google**
   - Models: Gemini Pro, PaLM, Bard
   - Source: AI Studio API and documentation
   - Update Frequency: Daily

4. **Hugging Face**
   - Models: Thousands of open-source models
   - Source: Model Hub API and trending pages
   - Update Frequency: Every 2 hours

5. **Replicate**
   - Models: Various AI models and demos
   - Source: API integration
   - Update Frequency: Daily

### News Sources
1. **TechCrunch AI** - Latest AI industry news
2. **VentureBeat AI** - AI business and funding news
3. **The Verge AI** - AI technology coverage
4. **OpenAI Blog** - Official OpenAI announcements
5. **Anthropic News** - Official Anthropic updates

## 🔧 Configuration

### Environment Variables
```env
# API Keys (optional - enables real-time API access)
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
HUGGINGFACE_API_KEY=your_hf_key
REPLICATE_API_KEY=your_replicate_key

# Scheduler Settings
UPDATE_INTERVAL_HOURS=2
MAX_CONCURRENT_SCRAPERS=5
SCRAPING_ENABLED=true

# Rate Limiting
REQUESTS_PER_MINUTE=100
REQUESTS_PER_HOUR=1000
```

### Real-Time Configuration (`app/core/realtime_config.py`)
- Customizable update intervals
- Provider-specific settings
- Rate limiting and timeout configurations
- News source management

## 🚀 Getting Started

### 1. **Enable Real-Time System**
```bash
# Start the application with scheduler
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The scheduler automatically starts and begins discovery cycles.

### 2. **Manual Discovery**
```bash
# Trigger immediate discovery
curl -X POST http://localhost:8000/api/admin/discovery/run
```

### 3. **Monitor System Status**
```bash
# Check discovery status
curl http://localhost:8000/api/admin/discovery/status

# Get system statistics
curl http://localhost:8000/api/admin/stats
```

### 4. **Register Webhooks**
```bash
# Register webhook for new model notifications
curl -X POST http://localhost:8000/api/webhooks/register \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://your-app.com/webhook",
    "events": ["model.created", "news.created"],
    "secret": "your_webhook_secret"
  }'
```

## 📈 Monitoring & Analytics

### System Metrics
- **Models Discovered**: Total new models found per cycle
- **News Articles**: New articles published per cycle
- **Provider Coverage**: Models by provider and category
- **Update Frequency**: Average time between discoveries
- **Error Rates**: Failed scraping attempts and API errors

### Trending Algorithm
The trending system considers:
- **Recency**: Newly released models get higher scores
- **Community Engagement**: Views, ratings, and comments
- **Provider Reputation**: Established providers get slight boost
- **Capability Score**: Advanced features increase trending potential

### Performance Optimization
- **Concurrent Scraping**: Multiple providers scraped simultaneously
- **Caching**: Temporary storage of frequently accessed data
- **Rate Limiting**: Respects provider API limits
- **Error Recovery**: Automatic retry with exponential backoff

## 🔒 Security & Reliability

### Data Validation
- **Input Sanitization**: All scraped data is cleaned and validated
- **Duplicate Prevention**: Sophisticated matching prevents duplicates
- **Quality Checks**: Models must meet minimum criteria
- **Source Verification**: Only trusted sources are scraped

### Error Handling
- **Graceful Degradation**: System continues if individual providers fail
- **Retry Logic**: Automatic retry for transient failures
- **Logging**: Comprehensive logging for debugging
- **Monitoring**: Health checks and status endpoints

### Rate Limiting
- **Provider Limits**: Respects each provider's API rate limits
- **Global Limits**: Overall system rate limiting
- **Backoff Strategies**: Exponential backoff for failed requests
- **Queue Management**: Request queuing during high load

## 🎯 Future Enhancements

### Planned Features
1. **Machine Learning Recommendations**: AI-powered model suggestions
2. **Real-Time Pricing Updates**: Live pricing from providers
3. **Performance Benchmarking**: Automated model performance testing
4. **Community Integration**: GitHub, Discord, Reddit integration
5. **Mobile Notifications**: Push notifications for new discoveries

### Integration Opportunities
1. **Slack/Discord Bots**: Notify teams about new AI models
2. **Email Newsletters**: Weekly AI model updates
3. **API Integrations**: Direct integration with other AI platforms
4. **Social Media**: Automatic posting of trending models
5. **Analytics Dashboards**: Real-time monitoring interfaces

## 📞 Support & Troubleshooting

### Common Issues
1. **Scheduler Not Running**: Check logs and restart application
2. **No New Models**: Verify provider APIs and network connectivity
3. **Webhook Failures**: Check endpoint URLs and authentication
4. **High Error Rates**: Review rate limits and API quotas

### Debugging
```bash
# Check application logs
tail -f logs/aimodelwiki.log

# Test webhook delivery
curl -X POST http://localhost:8000/api/webhooks/test \
  -d '{"url": "https://your-webhook.com", "event_type": "model.created"}'

# Manual discovery with verbose logging
curl -X POST http://localhost:8000/api/admin/discovery/run -v
```

---

**The real-time system ensures AIMODELWIKI stays current with the rapidly evolving AI landscape, providing users with the most up-to-date information about AI models and tools available in the market.**
