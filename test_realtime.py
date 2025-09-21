#!/usr/bin/env python3
"""
Test script for AIMODELWIKI Real-Time System
Demonstrates the automated discovery and update functionality
"""

import asyncio
import sys
import os
from datetime import datetime

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.services.data_discovery_service import AIModelDiscoveryService
from app.services.scheduler_service import scheduler
from app.core.database import SessionLocal


async def test_discovery_service():
    """Test the data discovery service"""
    print("🔍 Testing AI Model Discovery Service...")
    
    discovery_service = AIModelDiscoveryService()
    
    # Test model discovery
    print("\n📊 Discovering new AI models...")
    new_models = await discovery_service.discover_new_models()
    print(f"Found {len(new_models)} new models:")
    
    for model in new_models[:3]:  # Show first 3
        print(f"  - {model['name']} by {model['provider']}")
    
    # Test news discovery
    print("\n📰 Discovering AI news...")
    news_articles = await discovery_service.discover_ai_news()
    print(f"Found {len(news_articles)} news articles:")
    
    for article in news_articles[:2]:  # Show first 2
        print(f"  - {article['title']}")
    
    # Test database update
    print("\n💾 Updating database...")
    models_added = await discovery_service.update_database_with_new_models(new_models)
    news_added = await discovery_service.update_news_database(news_articles)
    
    print(f"Added {models_added} new models and {news_added} news articles")
    
    return {
        "models_found": len(new_models),
        "news_found": len(news_articles),
        "models_added": models_added,
        "news_added": news_added
    }


async def test_scheduler():
    """Test the scheduler service"""
    print("\n⏰ Testing Scheduler Service...")
    
    # Run a manual discovery cycle
    print("Running manual discovery cycle...")
    results = await scheduler.run_manual_discovery()
    
    print(f"Discovery cycle results: {results}")
    
    return results


def test_database_stats():
    """Test database statistics"""
    print("\n📈 Database Statistics...")
    
    db = SessionLocal()
    try:
        from app.models.models import AIModel, NewsArticle, Rating, Comment
        
        total_models = db.query(AIModel).count()
        total_news = db.query(NewsArticle).count()
        total_ratings = db.query(Rating).count()
        total_comments = db.query(Comment).count()
        
        print(f"Total AI Models: {total_models}")
        print(f"Total News Articles: {total_news}")
        print(f"Total Ratings: {total_ratings}")
        print(f"Total Comments: {total_comments}")
        
        # Show recent models
        recent_models = db.query(AIModel).order_by(AIModel.last_updated.desc()).limit(5).all()
        print("\nRecent Models:")
        for model in recent_models:
            print(f"  - {model.name} ({model.provider}) - Updated: {model.last_updated}")
        
        return {
            "total_models": total_models,
            "total_news": total_news,
            "total_ratings": total_ratings,
            "total_comments": total_comments
        }
        
    finally:
        db.close()


async def main():
    """Main test function"""
    print("🚀 AIMODELWIKI Real-Time System Test")
    print("=" * 50)
    print(f"Test started at: {datetime.now()}")
    
    try:
        # Test discovery service
        discovery_results = await test_discovery_service()
        
        # Test scheduler
        scheduler_results = await test_scheduler()
        
        # Test database stats
        db_stats = test_database_stats()
        
        # Summary
        print("\n" + "=" * 50)
        print("📋 Test Summary:")
        print(f"Models discovered: {discovery_results['models_found']}")
        print(f"News articles found: {discovery_results['news_found']}")
        print(f"Models added to DB: {discovery_results['models_added']}")
        print(f"News added to DB: {discovery_results['news_added']}")
        print(f"Total models in DB: {db_stats['total_models']}")
        print(f"Total news in DB: {db_stats['total_news']}")
        
        print("\n✅ All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
