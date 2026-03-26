# Social Post Deriver -- Settings

Copy this file to your private directory and rename it `settings-social-post-deriver.md`.
The skill will look for it there. Settings here override the skill's defaults.

---

## Batch Configuration

# Total posts to produce per batch
# Default: 100 (1 post/day for 3 months with buffer)
batch_size: 100

# Posts to derive per source URL
# Default: 10 (10 posts x 10 URLs = 100)
posts_per_url: 10

# Number of URLs to pull when discovering a blog or YouTube channel automatically
# Default: 10
urls_per_batch: 10

---

## Hashtags

# Hashtag preference for posts in this batch
# Options: none | mixed | all
# - none: no hashtags on any post
# - mixed: roughly half the batch includes 1-3 hashtags at the end, half has none (default)
# - all: every post ends with 1-3 hashtags
# The voice profile takes precedence over this setting if a hashtag preference
# is documented there.
hashtag_preference: mixed

---

## Voice Profile

# Path to the client voice profile document
# Example: /path/to/private/VoiceProfile_ClientName_2026-01-01.md
# Leave blank to proceed without a voice profile (skill will ask for brief voice notes)
voice_profile_path: ""

---

## Output

# Directory where batch CSV files are saved
# Default: current working directory
output_dir: ""

# Client name used in output filenames
# Example: HendricksRoofing
# If blank, skill will use the domain name or "Client"
client_name: ""
