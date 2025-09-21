#!/usr/bin/env python3
"""
Data seeding script for AIMODELWIKI
Populates the database with sample AI model data for testing and demonstration
"""

import asyncio
import sys
import os
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.core.database import SessionLocal, engine
from app.models.models import AIModel, Rating, Comment, NewsArticle, Base

def create_sample_ai_models():
    """Create sample AI model data"""
    return [
        AIModel(
            name="GPT-4",
            description="Advanced language model capable of complex reasoning, creative writing, and code generation with multimodal capabilities.",
            category="text",
            provider="OpenAI",
            model_type="transformer",
            capabilities=["text_generation", "code_generation", "conversational_ai", "creative_writing", "analysis"],
            supported_languages=["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh"],
            pricing_info={"input": "0.03", "output": "0.06", "currency": "USD", "free_tier": False},
            limits={"max_tokens": 128000, "requests_per_minute": 500, "context_window": 128000},
            release_date=datetime(2023, 3, 14),
            official_website="https://openai.com/gpt-4",
            documentation_url="https://platform.openai.com/docs/models/gpt-4",
            total_ratings=1250,
            average_rating=4.7,
            total_comments=89,
            views_count=15420
        ),
        AIModel(
            name="Claude 3 Opus",
            description="Anthropic's most powerful AI model with exceptional reasoning capabilities and long context understanding.",
            category="text",
            provider="Anthropic",
            model_type="transformer",
            capabilities=["text_generation", "analysis", "reasoning", "creative_writing", "code_generation"],
            supported_languages=["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh"],
            pricing_info={"input": "0.015", "output": "0.075", "currency": "USD", "free_tier": False},
            limits={"max_tokens": 200000, "requests_per_minute": 300, "context_window": 200000},
            release_date=datetime(2024, 1, 15),
            official_website="https://www.anthropic.com/claude",
            documentation_url="https://docs.anthropic.com/claude/reference",
            total_ratings=890,
            average_rating=4.8,
            total_comments=67,
            views_count=12350
        ),
        AIModel(
            name="DALL-E 3",
            description="Advanced image generation model that creates high-quality images from text descriptions with improved prompt following.",
            category="image",
            provider="OpenAI",
            model_type="diffusion",
            capabilities=["image_generation", "creative_design", "art_creation"],
            supported_languages=["en"],
            pricing_info={"standard": "0.040", "hd": "0.080", "currency": "USD", "free_tier": False},
            limits={"images_per_request": 4, "requests_per_minute": 50, "max_prompt_length": 4000},
            release_date=datetime(2023, 10, 12),
            official_website="https://openai.com/dall-e-3",
            documentation_url="https://platform.openai.com/docs/guides/images",
            total_ratings=2340,
            average_rating=4.6,
            total_comments=156,
            views_count=28900
        ),
        AIModel(
            name="Gemini Pro",
            description="Google's multimodal AI model capable of understanding text, images, audio, and video with strong reasoning abilities.",
            category="multimodal",
            provider="Google",
            model_type="transformer",
            capabilities=["text_generation", "image_analysis", "multimodal_reasoning", "code_generation", "translation"],
            supported_languages=["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh", "ar", "hi"],
            pricing_info={"input": "0.00125", "output": "0.005", "currency": "USD", "free_tier": True},
            limits={"max_tokens": 32768, "requests_per_minute": 1000, "context_window": 32768},
            release_date=datetime(2023, 12, 6),
            official_website="https://ai.google.dev/gemini",
            documentation_url="https://ai.google.dev/docs",
            total_ratings=1567,
            average_rating=4.4,
            total_comments=98,
            views_count=18750
        ),
        AIModel(
            name="Stable Diffusion XL",
            description="High-resolution image generation model that produces detailed, artistic images from text prompts.",
            category="image",
            provider="Stability AI",
            model_type="diffusion",
            capabilities=["image_generation", "art_creation", "creative_design", "photo_editing"],
            supported_languages=["en"],
            pricing_info={"free": "0", "premium": "0.02", "currency": "USD", "free_tier": True},
            limits={"max_resolution": "1024x1024", "requests_per_minute": 100},
            release_date=datetime(2023, 7, 26),
            official_website="https://stability.ai/stable-diffusion",
            documentation_url="https://platform.stability.ai/docs",
            total_ratings=3420,
            average_rating=4.5,
            total_comments=234,
            views_count=45200
        ),
        AIModel(
            name="CodeLlama 70B",
            description="Large language model specialized for code generation, completion, and debugging across multiple programming languages.",
            category="code",
            provider="Meta",
            model_type="transformer",
            capabilities=["code_generation", "code_completion", "debugging", "code_explanation", "refactoring"],
            supported_languages=["python", "javascript", "java", "cpp", "go", "rust", "php", "ruby", "swift"],
            pricing_info={"free": "0", "currency": "USD", "free_tier": True},
            limits={"max_tokens": 100000, "context_window": 100000},
            release_date=datetime(2023, 8, 24),
            official_website="https://ai.meta.com/llama/code-llama",
            documentation_url="https://github.com/facebookresearch/codellama",
            total_ratings=1890,
            average_rating=4.3,
            total_comments=145,
            views_count=22300
        ),
        AIModel(
            name="Whisper Large-v3",
            description="Advanced speech recognition model that can transcribe and translate audio in multiple languages with high accuracy.",
            category="audio",
            provider="OpenAI",
            model_type="transformer",
            capabilities=["speech_recognition", "transcription", "translation", "language_detection"],
            supported_languages=["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh", "ar", "hi", "th", "vi"],
            pricing_info={"free": "0", "currency": "USD", "free_tier": True},
            limits={"max_audio_length": "480", "supported_formats": ["mp3", "wav", "flac", "m4a"]},
            release_date=datetime(2023, 11, 7),
            official_website="https://openai.com/whisper",
            documentation_url="https://platform.openai.com/docs/guides/speech-to-text",
            total_ratings=2780,
            average_rating=4.6,
            total_comments=198,
            views_count=31200
        ),
        AIModel(
            name="Mistral 7B",
            description="Efficient small language model with strong performance for various tasks including instruction following and reasoning.",
            category="text",
            provider="Mistral AI",
            model_type="transformer",
            capabilities=["text_generation", "instruction_following", "reasoning", "conversational_ai"],
            supported_languages=["en", "es", "fr", "de", "it"],
            pricing_info={"free": "0", "currency": "USD", "free_tier": True},
            limits={"max_tokens": 32768, "context_window": 32768},
            release_date=datetime(2023, 9, 27),
            official_website="https://mistral.ai/",
            documentation_url="https://docs.mistral.ai/",
            total_ratings=1456,
            average_rating=4.2,
            total_comments=87,
            views_count=15600
        ),
        AIModel(
            name="Midjourney v6",
            description="Advanced AI art generator that creates highly detailed, artistic images with exceptional prompt understanding.",
            category="image",
            provider="Midjourney",
            model_type="diffusion",
            capabilities=["image_generation", "art_creation", "creative_design", "stylistic_rendering"],
            supported_languages=["en"],
            pricing_info={"basic": "10", "standard": "30", "pro": "60", "currency": "USD", "free_tier": False},
            limits={"images_per_month": "200", "resolution": "1024x1024"},
            release_date=datetime(2023, 12, 21),
            official_website="https://www.midjourney.com/",
            documentation_url="https://docs.midjourney.com/",
            total_ratings=4120,
            average_rating=4.7,
            total_comments=312,
            views_count=52300
        ),
        AIModel(
            name="PaLM 2",
            description="Google's advanced language model with strong multilingual capabilities and reasoning across multiple domains.",
            category="text",
            provider="Google",
            model_type="transformer",
            capabilities=["text_generation", "multilingual", "reasoning", "code_generation", "translation"],
            supported_languages=["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh", "ar", "hi", "th", "vi"],
            pricing_info={"input": "0.0025", "output": "0.0075", "currency": "USD", "free_tier": True},
            limits={"max_tokens": 8192, "requests_per_minute": 600, "context_window": 8192},
            release_date=datetime(2023, 5, 10),
            official_website="https://ai.google/discover/palm2/",
            documentation_url="https://ai.google.dev/docs",
            total_ratings=2134,
            average_rating=4.3,
            total_comments=167,
            views_count=24500
        )
    ]

def create_sample_ratings():
    """Create sample rating data"""
    return [
        Rating(
            ai_model_id=1,
            user_id="user_001",
            rating=5.0,
            review_text="Exceptional performance for complex reasoning tasks. The multimodal capabilities are impressive.",
            performance_rating=5.0,
            ease_of_use_rating=4.5,
            value_for_money_rating=4.0,
            created_at=datetime.now() - timedelta(days=2)
        ),
        Rating(
            ai_model_id=1,
            user_id="user_002",
            rating=4.5,
            review_text="Great for creative writing and analysis. Sometimes struggles with very recent events.",
            performance_rating=4.5,
            ease_of_use_rating=5.0,
            value_for_money_rating=4.0,
            created_at=datetime.now() - timedelta(days=5)
        ),
        Rating(
            ai_model_id=2,
            user_id="user_003",
            rating=5.0,
            review_text="Outstanding reasoning capabilities and long context handling. Worth the premium price.",
            performance_rating=5.0,
            ease_of_use_rating=4.8,
            value_for_money_rating=4.5,
            created_at=datetime.now() - timedelta(days=1)
        ),
        Rating(
            ai_model_id=3,
            user_id="user_004",
            rating=4.8,
            review_text="Amazing image quality and prompt understanding. Creates stunning artwork.",
            performance_rating=4.8,
            ease_of_use_rating=4.5,
            value_for_money_rating=4.2,
            created_at=datetime.now() - timedelta(days=3)
        ),
        Rating(
            ai_model_id=4,
            user_id="user_005",
            rating=4.3,
            review_text="Good multimodal capabilities and free tier is generous. Great for experimentation.",
            performance_rating=4.3,
            ease_of_use_rating=4.5,
            value_for_money_rating=5.0,
            created_at=datetime.now() - timedelta(days=4)
        )
    ]

def create_sample_comments():
    """Create sample comment data"""
    return [
        Comment(
            ai_model_id=1,
            user_id="user_006",
            content="I've been using GPT-4 for my research work and it's been incredibly helpful for analyzing complex datasets and generating insights.",
            created_at=datetime.now() - timedelta(hours=6),
            helpful_votes=12,
            is_helpful=True
        ),
        Comment(
            ai_model_id=1,
            user_id="user_007",
            content="The code generation capabilities are impressive, but sometimes it generates code that needs debugging.",
            created_at=datetime.now() - timedelta(hours=12),
            helpful_votes=8,
            is_helpful=True
        ),
        Comment(
            ai_model_id=2,
            user_id="user_008",
            content="Claude 3 Opus has excellent reasoning abilities. It's particularly good at explaining complex concepts clearly.",
            created_at=datetime.now() - timedelta(hours=8),
            helpful_votes=15,
            is_helpful=True
        ),
        Comment(
            ai_model_id=3,
            user_id="user_009",
            content="DALL-E 3 creates beautiful images, but the pricing can add up quickly for high-volume projects.",
            created_at=datetime.now() - timedelta(hours=10),
            helpful_votes=6,
            is_helpful=True
        ),
        Comment(
            ai_model_id=4,
            user_id="user_010",
            content="Gemini Pro is great for multilingual tasks. The free tier makes it perfect for learning and experimentation.",
            created_at=datetime.now() - timedelta(hours=4),
            helpful_votes=9,
            is_helpful=True
        )
    ]

def create_sample_news():
    """Create sample news data"""
    return [
        NewsArticle(
            title="OpenAI Releases GPT-4 Turbo with Improved Speed and Lower Costs",
            content="OpenAI has announced the release of GPT-4 Turbo, featuring significant improvements in processing speed and reduced costs. The new model maintains the same high-quality outputs while being more efficient for developers and businesses.",
            summary="OpenAI launches GPT-4 Turbo with better performance and reduced pricing for improved accessibility.",
            author="AI News Team",
            source_url="https://openai.com/blog/gpt-4-turbo",
            published_at=datetime.now() - timedelta(days=1),
            related_models=[1],
            tags=["OpenAI", "GPT-4", "release", "pricing"],
            views_count=1250,
            is_featured=True
        ),
        NewsArticle(
            title="Anthropic Introduces Claude 3.5 Sonnet with Enhanced Reasoning",
            content="Anthropic has unveiled Claude 3.5 Sonnet, their latest AI model with improved reasoning capabilities and better performance on complex tasks. The model shows significant improvements in mathematical reasoning and code generation.",
            summary="Anthropic's new Claude 3.5 Sonnet model offers enhanced reasoning and coding capabilities.",
            author="Tech Reporter",
            source_url="https://www.anthropic.com/news/claude-3-5-sonnet",
            published_at=datetime.now() - timedelta(days=3),
            related_models=[2],
            tags=["Anthropic", "Claude", "reasoning", "AI"],
            views_count=890,
            is_featured=True
        ),
        NewsArticle(
            title="Google Expands Gemini Pro Access with New API Features",
            content="Google has announced expanded access to Gemini Pro through their AI Studio platform, along with new API features for developers. The updates include improved multimodal capabilities and better integration tools.",
            summary="Google expands Gemini Pro access and introduces new developer-friendly API features.",
            author="Developer News",
            source_url="https://ai.google.dev/updates",
            published_at=datetime.now() - timedelta(days=5),
            related_models=[4, 10],
            tags=["Google", "Gemini", "API", "developers"],
            views_count=756,
            is_featured=False
        ),
        NewsArticle(
            title="Stability AI Launches Stable Diffusion 3 with Better Text Rendering",
            content="Stability AI has released Stable Diffusion 3, featuring significant improvements in text rendering and image quality. The new model addresses previous limitations in generating readable text within images.",
            summary="Stability AI's Stable Diffusion 3 improves text rendering and overall image generation quality.",
            author="AI Art News",
            source_url="https://stability.ai/news/stable-diffusion-3",
            published_at=datetime.now() - timedelta(days=7),
            related_models=[5],
            tags=["Stability AI", "Stable Diffusion", "image generation", "text rendering"],
            views_count=1120,
            is_featured=False
        ),
        NewsArticle(
            title="Meta Open-Sources CodeLlama 2 with Enhanced Programming Support",
            content="Meta has released CodeLlama 2 as an open-source model, featuring improved code generation and debugging capabilities. The model supports more programming languages and offers better context understanding for complex codebases.",
            summary="Meta's open-source CodeLlama 2 provides enhanced programming support and debugging features.",
            author="Open Source News",
            source_url="https://ai.meta.com/blog/codellama-2",
            published_at=datetime.now() - timedelta(days=10),
            related_models=[6],
            tags=["Meta", "CodeLlama", "open source", "programming"],
            views_count=934,
            is_featured=False
        ),
        NewsArticle(
            title="Midjourney v6.1 Improves Prompt Understanding and Style Consistency",
            content="Midjourney has updated to version 6.1 with better prompt understanding and more consistent style application. Users report improved results with complex multi-part prompts and better adherence to style specifications.",
            summary="Midjourney v6.1 enhances prompt understanding and delivers more consistent artistic styles.",
            author="Art AI News",
            source_url="https://docs.midjourney.com/v6-1",
            published_at=datetime.now() - timedelta(days=12),
            related_models=[9],
            tags=["Midjourney", "art generation", "prompt understanding", "style"],
            views_count=1456,
            is_featured=True
        )
    ]

def seed_database():
    """Main function to seed the database with sample data"""
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create database session
    db = SessionLocal()
    
    try:
        print("🌱 Starting database seeding...")
        
        # Check if data already exists
        existing_models = db.query(AIModel).count()
        if existing_models > 0:
            print(f"⚠️  Database already contains {existing_models} models. Skipping seeding.")
            return
        
        # Create and add AI models
        print("📝 Creating AI models...")
        ai_models = create_sample_ai_models()
        for model in ai_models:
            db.add(model)
        db.commit()
        print(f"✅ Created {len(ai_models)} AI models")
        
        # Create and add ratings
        print("⭐ Creating ratings...")
        ratings = create_sample_ratings()
        for rating in ratings:
            db.add(rating)
        db.commit()
        print(f"✅ Created {len(ratings)} ratings")
        
        # Create and add comments
        print("💬 Creating comments...")
        comments = create_sample_comments()
        for comment in comments:
            db.add(comment)
        db.commit()
        print(f"✅ Created {len(comments)} comments")
        
        # Create and add news articles
        print("📰 Creating news articles...")
        news_articles = create_sample_news()
        for article in news_articles:
            db.add(article)
        db.commit()
        print(f"✅ Created {len(news_articles)} news articles")
        
        print("🎉 Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
