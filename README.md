# AI Learning System - Modular Architecture

A personalized AI-powered learning assessment system built with SOLID principles and clean architecture.

## 📁 Project Structure

```
ai-tutor/
├── main.py              # Main application entry point
├── learning_system.py   # Core learning system orchestrator
├── models.py           # Data models and enums
├── protocols.py        # Interface definitions (protocols)
├── config.py           # System configuration constants
├── base.py             # Abstract base classes and mixins
├── ai_client.py        # AI client implementation
├── parsers.py          # Specialized text parsers
├── services.py         # Business logic services
├── utils.py            # Utility classes
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🏗️ Architecture Overview

### SOLID Principles Applied

#### 1. **Single Responsibility Principle (SRP)**
- **`models.py`**: Data structures only
- **`parsers.py`**: Text parsing logic only
- **`utils.py`**: Utility functions only
- **`ai_client.py`**: AI communication only
- **`services.py`**: Business logic services only

#### 2. **Open/Closed Principle (OCP)**
- **Protocols**: Easy to extend with new implementations
- **Base classes**: New parsers can inherit without modification
- **Plugin architecture**: New AI clients can be added

#### 3. **Liskov Substitution Principle (LSP)**
- All parsers implement `BaseParser`
- AI clients follow `AIClientProtocol`
- Substitutable components

#### 4. **Interface Segregation Principle (ISP)**
- **`AIClientProtocol`**: Only AI generation methods
- **`ResourceFetcherProtocol`**: Only resource fetching
- **`TextParserProtocol`**: Only parsing methods

#### 5. **Dependency Inversion Principle (DIP)**
- High-level modules depend on abstractions
- Dependency injection throughout
### DRY (Don't Repeat Yourself) Principles

- **`config.py`**: Centralized constants
- **`base.py`**: Shared functionality
- **Common parsing methods**: Reused across parsers
- **Utility classes**: Shared extraction logic

## � Module Descriptions

### Core Modules

- **`main.py`**: Application entry point with user interaction flow
- **`learning_system.py`**: Main orchestrator that coordinates all components
- **`models.py`**: Type-safe data structures for the domain

### Infrastructure

- **`ai_client.py`**: Optimized Llama3 client with GPU support
- **`config.py`**: System-wide configuration and constants
- **`protocols.py`**: Interface contracts for dependency injection

### Business Logic

- **`services.py`**: Question generation and business services
- **`parsers.py`**: Specialized parsers for different content types
- **`utils.py`**: Reusable utility classes for extraction tasks

### Foundation

- **`base.py`**: Abstract base classes and mixins for common functionality

## 🚀 Usage

### Running the Application
```bash
python main.py
```

### Extending the System

#### Adding a New AI Client
1. Implement `AIClientProtocol` in a new file
2. Inject it into `FullyAILearningSystem`

#### Adding a New Parser
1. Inherit from `BaseParser` in `parsers.py`
2. Implement the `parse()` method
3. Use shared utility methods from base class

#### Adding New Configuration
1. Add constants to `SystemConfig` in `config.py`
2. Import and use throughout the system

## 🛠️ Dependencies

```bash
pip install -r requirements.txt
```

Required packages:
- `requests`: HTTP client for API calls
- `python-dotenv`: Environment variable management (optional)

## 🎯 Benefits of This Architecture

### Maintainability
- **Clear separation of concerns**
- **Easy to locate and modify specific functionality**
- **Consistent patterns throughout**

### Testability
- **Small, focused classes**
- **Dependency injection enables mocking**
- **Pure functions in utilities**

### Extensibility
- **Interface-based design**
- **Plugin architecture**
- **Easy to add new features**

### Readability
- **Self-documenting code structure**
- **Clear module responsibilities**
- **Consistent naming conventions**

### Reusability
- **Shared base classes**
- **Utility functions**
- **Configuration constants**

## 🔧 Development Guidelines

### Adding New Features
1. Identify the appropriate module based on responsibility
2. Follow existing patterns and conventions
3. Use dependency injection where appropriate
4. Add to `config.py` if configuration is needed

### Code Style
- Follow PEP 8 naming conventions
- Use type hints consistently
- Add docstrings to all public methods
- Keep classes focused on single responsibility

### Error Handling
- Use appropriate exception types
- Provide meaningful error messages
- Implement graceful fallbacks where possible

## 📈 Performance Considerations

- **GPU optimization** in AI client
- **Connection pooling** for HTTP requests
- **Lazy loading** where appropriate
- **Efficient parsing** with compiled regex patterns

This architecture provides a solid foundation for building scalable, maintainable AI learning systems while following software engineering best practices.

## 🆘 Support

### Getting Help
1. Check this README for common solutions
2. Verify system requirements are met
3. Test Ollama connection independently
4. Check API key configuration for Tavily

### Known Limitations
- Requires stable internet for resource fetching
- Performance depends on GPU availability
- Limited to English language content
- Tavily API has usage limits on free tier

## 🚀 Future Roadmap

### Planned Features
- [ ] Multi-modal learning (images, videos)
- [ ] Progress tracking across sessions
- [ ] Collaborative learning features
- [ ] Advanced analytics dashboard
- [ ] Integration with popular LMS platforms
- [ ] Mobile companion app
- [ ] Offline resource caching
- [ ] Multi-language support

---

**Happy Learning! 🌟**

*Built with ❤️ for learners everywhere*
