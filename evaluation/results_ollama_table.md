| Metric | Value |
|---|---|
| Mode | ollama |
| Prompts | 21 |
| Tool-call accuracy | 90% |
| Valid-plan rate | 100% |
| Average latency (s) | 8.216 |
| Median latency (s) | 5.199 |
| Slowest answer (s) | 26.496 |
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
| p14 | compound | 26.496 | get_player_resources get_visible_enemies get_recent_events get_technology_status estimate_plan_cost estimate_plan_cost estimate_plan_cost estimate_plan_cost |
| p05 | compound | 21.144 | get_visible_enemies get_army_status estimate_plan_cost search_game_knowledge get_recent_events get_technology_status |
| p11 | compound | 18.605 | get_visible_enemies get_recent_events estimate_plan_cost estimate_plan_cost get_army_status search_game_knowledge search_game_knowledge search_game_knowledge search_game_knowledge get_player_resources |
