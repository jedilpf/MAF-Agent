import sys
try:
    import openai
    import opentelemetry
    print("✅ All dependencies installed successfully.")
    print(f"OpenAI Version: {openai.__version__}")
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
