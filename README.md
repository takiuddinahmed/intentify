# Intentify

A FastAPI-based microservice for classifying user intents using Large Language Models (LLMs). This service provides a clean REST API for intent classification, supporting various e-commerce related intents.

## 🚀 Features

- **Intent Classification**: Classify user queries into predefined intents
- **LLM Integration**: Uses llama.cpp server for model inference
- **RESTful API**: Clean FastAPI endpoints with automatic documentation
- **Docker Support**: Easy deployment with Docker and Docker Compose
- **Health Checks**: Built-in health monitoring
- **Type Safety**: Full type hints and Pydantic models

## 📋 Supported Intents

- `buy_product` - User wants to purchase a product
- `search_product` - User is searching for products
- `compare_products` - User wants to compare different products
- `ask_review` - User is asking for product reviews
- `check_availability` - User wants to check product availability

## 🏗️ Architecture

```
┌─────────────────┐    HTTP    ┌─────────────────┐
│   FastAPI App   │ ────────── │  llama.cpp      │
│   (Port 8000)   │            │  Server         │
│                 │            │  (Port 8080)    │
└─────────────────┘            └─────────────────┘
```

## 🛠️ Prerequisites

- Docker and Docker Compose
- Python 3.12+ (for local development)
- A GGUF model file (e.g., Gemma-3-270M)

## 📦 Installation

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd intentify
   ```

2. **Download a GGUF model**
   ```bash
   mkdir -p models
   # Download your preferred GGUF model to the models/ directory
   # Example: gemma-3-270m-chat/gemma-3-270m-it-Q8_0.gguf
   ```

3. **Update the model path in docker-compose.yml**
   ```yaml
   command: >
     --model /models/your-model-file.gguf
   ```

4. **Start the services**
   ```bash
   docker-compose up -d
   ```

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd intentify
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables**
   ```bash
   export MODEL_API="http://localhost:8080/completion"
   ```

5. **Start the model server** (you'll need llama.cpp server running)

6. **Run the application**
   ```bash
   python main.py
   ```

## 🚀 Usage

### API Endpoints

#### Health Check
```bash
GET /health
```
Returns the health status of the service.

#### Get Supported Intents
```bash
GET /intents
```
Returns a list of all supported intents.

#### Classify Intent
```bash
POST /intent
Content-Type: application/json

{
  "text": "I want to buy a new laptop"
}
```

**Response:**
```json
{
  "intent": "buy_product"
}
```

### Example Usage

#### Using curl
```bash
# Health check
curl http://localhost:8000/health

# Get supported intents
curl http://localhost:8000/intents

# Classify intent
curl -X POST http://localhost:8000/intent \
  -H "Content-Type: application/json" \
  -d '{"text": "Can you help me find a good smartphone?"}'
```

#### Using Python
```python
import requests

# Classify intent
response = requests.post(
    "http://localhost:8000/intent",
    json={"text": "I want to compare iPhone and Samsung"}
)
result = response.json()
print(f"Intent: {result['intent']}")
```

## 📚 API Documentation

Once the service is running, you can access the interactive API documentation at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔧 Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `MODEL_API` | `http://model:8080/completion` | URL of the llama.cpp server |

### Model Configuration

The model server configuration can be adjusted in `docker-compose.yml`:

```yaml
command: >
  --model /models/your-model.gguf
  --host 0.0.0.0
  --port 8080
  --threads 4
  --ctx-size 2048
```

## 🧪 Testing

### Manual Testing
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test intent classification
curl -X POST http://localhost:8000/intent \
  -H "Content-Type: application/json" \
  -d '{"text": "Show me the best laptops under $1000"}'
```

### Expected Responses
- Health check should return: `{"status": "healthy", "service": "intentify"}`
- Intent classification should return one of the supported intents

## 🐳 Docker Commands

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild and restart
docker-compose up -d --build

# View running containers
docker-compose ps
```

## 🔍 Troubleshooting

### Common Issues

1. **Model not found**
   - Ensure the GGUF model file exists in the `models/` directory
   - Check the model path in `docker-compose.yml`

2. **Service not starting**
   - Check logs: `docker-compose logs`
   - Ensure ports 8000 and 8080 are available

3. **Model API connection failed**
   - Verify the model service is running: `docker-compose ps`
   - Check the `MODEL_API` environment variable

4. **Health check failures**
   - Ensure curl is available in the container
   - Check if the service is responding on the correct port

### Logs
```bash
# View app logs
docker-compose logs app

# View model logs
docker-compose logs model

# Follow logs in real-time
docker-compose logs -f
```

## 📁 Project Structure

```
intentify/
├── itentify/
│   ├── __init__.py
│   └── app.py              # FastAPI application
├── models/                 # GGUF model files
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
└── README.md              # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section
2. Review the logs
3. Open an issue on GitHub

## 🔄 Version History

- **v1.0.0**: Initial release with basic intent classification