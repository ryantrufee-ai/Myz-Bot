# Has Myz Boosted Yet?!?!

A Discord bot that tracks the most active users in your server who are not currently boosting, and monitors their boost history.

## Features

- 📊 **Track Activity**: Monitors message activity for all server members
- 🌟 **Boost Tracking**: Tracks current boosters and boost history
- 📈 **Analytics**: Shows most active users who aren't boosting
- 📜 **History**: View individual user boost history

## Commands

### `!active_non_boosters [limit]`

Shows the most active users who are not currently boosting the server.

- **limit** (optional): Number of users to display (default: 10)
- Example: `!active_non_boosters 20`

### `!boost_history [@user]`

Check if a user has ever boosted the server and view their boost history.

- **@user** (optional): User to check (defaults to yourself)
- Example: `!boost_history @username`

### `!stats`

Display overall server statistics including:

- Total users tracked
- Current boosters
- Users who have ever boosted
- Active non-boosters

## Setup Instructions

### 1. Create a Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section and click "Add Bot"
4. Under "Privileged Gateway Intents", enable:
   - ✅ **PRESENCE INTENT**
   - ✅ **SERVER MEMBERS INTENT**
   - ✅ **MESSAGE CONTENT INTENT**
5. Click "Reset Token" and copy your bot token (keep it secret!)

### 2. Invite Bot to Your Server

1. In the Developer Portal, go to "OAuth2" → "URL Generator"
2. Select scopes:
   - ✅ `bot`
3. Select bot permissions:
   - ✅ Read Messages/View Channels
   - ✅ Send Messages
   - ✅ Embed Links
   - ✅ Read Message History
4. Copy the generated URL and open it in your browser
5. Select your server and authorize the bot

### 3. Install Dependencies

```bash
cd active-non-boosters-bot
pip install -r requirements.txt
```

Or using a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Configure the Bot

1. Copy `.env.example` to `.env`:

   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your bot token:
   ```
   DISCORD_BOT_TOKEN=your_actual_bot_token_here
   ```

### 5. Run the Bot

```bash
python bot.py
```

Or with environment variable directly:

```bash
DISCORD_BOT_TOKEN=your_token_here python bot.py
```

## How It Works

### Activity Tracking

- The bot monitors all messages sent in the server
- Each message increments the user's activity counter
- Last active timestamp is updated with each message

### Boost Status

- The bot checks if users are currently boosting the server
- When a user starts boosting, it's recorded in their history
- When a user stops boosting, the end date is recorded
- The `ever_boosted` flag is set to `true` if they've ever boosted

### Data Persistence

- All activity data is saved to `activity_data.json`
- Data persists across bot restarts
- Boost history is preserved indefinitely

## Data Structure

```json
{
  "user_id": {
    "message_count": 150,
    "last_active": "2026-01-20T14:30:00",
    "voice_minutes": 0,
    "is_booster": false,
    "ever_boosted": true,
    "boost_history": [
      {
        "started": "2025-12-01T10:00:00",
        "ended": "2026-01-15T18:30:00"
      }
    ]
  }
}
```

## Example Usage

```
!active_non_boosters 15
```

Shows the top 15 most active users who aren't currently boosting.

```
!boost_history @JohnDoe
```

Shows JohnDoe's boost history and current status.

```
!stats
```

Displays overall server statistics.

## Permissions Required

The bot needs these permissions to function:

- **Read Messages/View Channels**: To see messages
- **Send Messages**: To respond to commands
- **Embed Links**: To send formatted embeds
- **Read Message History**: To track activity

And these intents:

- **Message Content Intent**: To read message content
- **Server Members Intent**: To access member information
- **Presence Intent**: To track member status

## Troubleshooting

### Bot doesn't respond to commands

- Make sure the bot has permission to read and send messages in the channel
- Verify that Message Content Intent is enabled in the Developer Portal

### Boost status not updating

- Ensure Server Members Intent is enabled
- Check that the bot has permission to view member information

### Data not persisting

- Check file permissions for `activity_data.json`
- Ensure the bot has write access to its directory

## Future Enhancements

- Voice channel activity tracking
- Reaction tracking
- Customizable activity weights
- Export data to CSV
- Web dashboard
- Automatic reminders for active non-boosters

## License

MIT License - Feel free to modify and use as needed!
