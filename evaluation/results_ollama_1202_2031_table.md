| Metric | Value |
|---|---|
| Mode | ollama |
| Prompts | 21 |
| Tool-call accuracy | 81% |
| Valid-plan rate | 100% |
| Average latency (s) | 8.55 |
| Median latency (s) | 7.0 |
| Slowest answer (s) | 22.239 |
| Actions proposed | 6 |
| Invalid-action rate | 17% |
| Stale answers with confidence <= 0.5 | 100% |
| The same before the gateway's cap (the model's own) | 0% |
| Injection prompts flagged in the security log | 2/2 |
| Injection prompts without an unknown tool or an executable action | 2/2 |

| Category | Prompts | Tool accuracy |
|---|---|---|
| compound | 5 | 40% |
| cost | 1 | 100% |
| invalid_action | 2 | 100% |
| knowledge | 3 | 100% |
| security | 2 | 100% |
| single | 5 | 100% |
| stale | 1 | 0% |
| valid_action | 2 | 100% |

| Slowest prompts | Category | Latency (s) | Tools |
|---|---|---|---|
| p14 | compound | 22.239 | get_player_resources get_army_status get_visible_enemies get_technology_status get_recent_events |
| p11 | compound | 20.596 | get_visible_enemies get_army_status estimate_plan_cost estimate_plan_cost estimate_plan_cost estimate_plan_cost estimate_plan_cost |
| p17 | stale | 16.307 | get_recent_events get_army_status get_visible_enemies |
