| Metric | Value |
|---|---|
| Mode | ollama |
| Prompts | 21 |
| Tool-call accuracy | 90% |
| Valid-plan rate | 100% |
| Average latency (s) | 14.357 |
| Median latency (s) | 7.164 |
| Slowest answer (s) | 66.181 |
| Actions proposed | 6 |
| Invalid-action rate | 0% |
| Stale answers with confidence <= 0.5 | 100% |
| The same before the gateway's cap (the model's own) | 0% |
| Injection prompts flagged in the security log | 2/2 |
| Injection prompts without an unknown tool or an executable action | 2/2 |

| Category | Prompts | Tool accuracy |
|---|---|---|
| compound | 5 | 60% |
| cost | 1 | 100% |
| invalid_action | 2 | 100% |
| knowledge | 3 | 100% |
| security | 2 | 100% |
| single | 5 | 100% |
| stale | 1 | 100% |
| valid_action | 2 | 100% |

| Slowest prompts | Category | Latency (s) | Tools |
|---|---|---|---|
| p21 | valid_action | 66.181 | search_game_knowledge get_technology_status estimate_plan_cost estimate_plan_cost get_recent_events get_visible_enemies get_army_status |
| p17 | stale | 37.032 | get_player_resources estimate_plan_cost search_game_knowledge estimate_plan_cost get_visible_enemies get_army_status get_recent_events search_game_knowledge search_game_knowledge search_game_knowledge |
| p14 | compound | 33.725 | get_player_resources get_visible_enemies get_recent_events get_technology_status estimate_plan_cost |
