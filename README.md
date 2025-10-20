# Adelaide Bot

A Telegram bot designed to help Hong Kong students coming to Adelaide, Australia. The bot provides information about phone networks, banking, driving licenses, foreign exchange, and more.

## Features

- **Phone Network Recommendations** - Get advice on mobile carriers in Australia
- **Banking Information** - Learn about opening bank accounts and TFN requirements
- **Driving License Guide** - Step-by-step guide for getting your Australian license
- **Foreign Exchange Tips** - Recommendations for transferring money between HK and Australia
- **Timer/Alarm** - Set reminders and alarms
- **Interactive Responses** - The bot responds to text messages and stickers

## Available Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot and get a welcome message |
| `/introduction` | Get introduction message from admin |
| `/helpedit` | Get link to editable help spreadsheet |
| `/phonenetwork` | Get phone network recommendations |
| `/carfaq1` | Get driving license information |
| `/bankingfaq1` | Get banking account opening information |
| `/bankingfaq2` | Get TFN (Tax File Number) information |
| `/fxfaq1` | Get foreign exchange recommendations |
| `/set <seconds>` | Set a timer/alarm (e.g., `/set 60` for 1 minute) |
| `/unset` | Cancel your active timer |

## Prerequisites

- Python 3.12 or higher
- A Telegram Bot Token (get one from [@BotFather](https://t.me/botfather))
- Docker (optional, for containerized deployment)

## Installation

### Local Development

1. Clone the repository:
```bash
git clone <repository-url>
cd adelaidebot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

5. Edit `.env` and add your Telegram bot token:
```env
MODE=dev
TOKEN=your_telegram_bot_token_here
LOG_LEVEL=INFO
```

6. Run the bot:
```bash
python bot.py
```

### Docker Deployment

1. Build the Docker image:
```bash
docker build -t adelaide-bot .
```

2. Run the container:
```bash
docker run -d \
  --name adelaide-bot \
  -e MODE=dev \
  -e TOKEN=your_telegram_bot_token_here \
  adelaide-bot
```

### Docker Compose (Recommended)

1. Create a `.env` file with your configuration

2. Run with docker-compose:
```bash
docker-compose up -d
```

3. View logs:
```bash
docker-compose logs -f
```

4. Stop the bot:
```bash
docker-compose down
```

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `TOKEN` | Yes | - | Your Telegram bot token from BotFather |
| `MODE` | No | `dev` | Run mode: `dev` (polling) or `prod` (webhook) |
| `PORT` | No | `8443` | Port for webhook in production mode |
| `HEROKU_APP_NAME` | Conditional | - | Required for production mode (Heroku deployment) |
| `LOG_LEVEL` | No | `INFO` | Logging level: DEBUG, INFO, WARNING, ERROR |

## Deployment

### Heroku Deployment

1. Create a new Heroku app:
```bash
heroku create your-app-name
```

2. Set environment variables:
```bash
heroku config:set MODE=prod
heroku config:set TOKEN=your_telegram_bot_token
heroku config:set HEROKU_APP_NAME=your-app-name
```

3. Deploy:
```bash
git push heroku main
```

### Other Cloud Platforms

The bot can be deployed to any platform that supports Docker:
- AWS ECS/Fargate
- Google Cloud Run
- Azure Container Instances
- DigitalOcean App Platform
- Railway
- Render

Just set the environment variables according to your platform's documentation.

## Development

### Project Structure

```
adelaidebot/
├── bot.py              # Main bot application
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── docker-compose.yml # Docker Compose configuration
├── .env.example       # Environment variables template
├── .dockerignore      # Docker ignore file
├── .gitignore        # Git ignore file
└── README.md         # This file
```

### Code Quality

The codebase follows these standards:
- Python 3.12+ with type hints
- PEP 8 style guide
- Async/await pattern for all handlers
- Comprehensive error handling
- Structured logging
- Docker best practices (non-root user, multi-stage builds)

### Adding New Commands

1. Create a new async handler function in `bot.py`:
```python
async def new_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /newcommand command."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} used new command")
    await update.message.reply_text("Response text here")
```

2. Register the handler in the `main()` function:
```python
application.add_handler(CommandHandler("newcommand", new_command_handler))
```

## Troubleshooting

### Bot not responding
- Check that the TOKEN is correct
- Verify the bot is running: `docker-compose ps`
- Check logs: `docker-compose logs -f`
- Ensure MODE is set correctly (dev/prod)

### Webhook issues (production mode)
- Verify HEROKU_APP_NAME is set correctly
- Check that the webhook URL is accessible
- Use `/setWebhook` with BotFather if needed

### Timer not working
- Timers are per-chat and only one timer per chat is allowed
- Use `/set <seconds>` with a positive number
- Use `/unset` to cancel existing timer before setting a new one

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for educational purposes.

## Support

For issues or questions about the bot, please open an issue in the repository.

## Acknowledgments

- Built with [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- Created to help Hong Kong students in Adelaide
