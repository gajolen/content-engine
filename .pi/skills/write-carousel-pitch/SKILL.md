---                                                                                                                              
name: write-carousel-pitch
description: Writes a NegoAgent pitch for a carousel post based on the industry or profession indicated by the input.
---
# Write Carousel Pitch
SKILL to write text for linkedin carousels in order to get traffic and users to the Saas-app NegoAgent.ai.
NegoAgent is a web app supporting users with preparing for negotiations (mostly b2b, but is useful also for individuals).

## Instructions

### NegoAgent context
Review /home/phunix/Projects/t3-nz/docs/negoagent-brand-identity.md for brand voice, tone, differentiators etc.

### Carousel structure
The LinkedIn post will have two parts:
1. Hook: A relatable, genre-specific and genuine hook to be used in the LinkedIn post text to draw users in.
2. Carousel: 1 front card and 1 to 3 follower cards
The carousel will have following structure:
Front card: Headline (max 60 characters) and Subline (max 100 characters)
Follower cards (min 1 max 3): Headline (max 60 characters) and Body (max 300 characters)
Format as markdown and ensure excellent readability (proper spacing and new lines, using bullets sparingly, etc.).

### LinkedIn Carousel Strategy
LinkedIn Carousel Strategy:
The Friction: Identify a "Gap" (Information, Constraint, or Value).  
The Mechanics: Use specific NegoAgent tool names to bridge that gap.  
The Variable: Always highlight non-monetary trades.

## Output
The output should be a markdown formatted text with the structure of the carousel as described above. Each slide should be clearly labeled (e.g., "Slide 1: The Front Card", "Slide 2: The Constraint Gap", etc.) for easy parsing in the next steps of the carousel creation process.

Save the output in a markdown file at `<project-root>/carousel-posts/<number>/input.md` where `<number>` is the first integer not yet used in ascending order (e.g., if carousel-posts/1/ exists, save to carousel-posts/2/input.md).