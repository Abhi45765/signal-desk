# Signal Desk: AI lead finder for SigNoz

Companies paying too much for Datadog are SigNoz's best leads. Signal Desk finds them automatically.

It pulls Hacker News comments where people talk about their Datadog bill, then uses an AI to sort each one:

- buyer: their team wants to switch or is choosing a tool right now
- pain: complaining, but not ready to act
- noise: ads, article questions, or off-topic

## Measured accuracy

I hand-labeled the comments and compared them to the AI's labels. The first version was right 60% of the time. I rewrote its rules based on the mistakes it made, and it reached 90%.

## What's next

Score the leads, then send the top buyers straight to the sales team in Slack and HubSpot.
