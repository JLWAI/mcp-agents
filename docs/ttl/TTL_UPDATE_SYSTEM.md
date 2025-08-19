# TTL Documentation Update System

## Overview
The TTL (Time To Live) system ensures agent documentation remains current and accurate by automatically triggering updates based on multiple criteria.

## TTL Update Triggers

### 1. Time-Based Expiration
```python
# TTL Schedule by Documentation Type
TTL_SCHEDULES = {
    "knowledge_base": 30,      # 30 days - API changes, new regulations
    "tool_requirements": 90,   # 90 days - System dependencies, versions
    "template_formats": 180,   # 180 days - Output format evolution
    "validation_benchmarks": 60, # 60 days - Performance thresholds
    "llm_configurations": 120   # 120 days - Model updates, parameter tuning
}

# Implementation: Cron job checks TTL daily
0 2 * * * cd /mcp-agents && python3 scripts/check_ttl_expiration.py
```

### 2. Event-Based Updates
```python
# Automatic TTL invalidation triggers
TTL_INVALIDATION_EVENTS = {
    # Federal system changes
    "usajobs_api_change": ["COLLECTION_PIPELINE_MONITOR", "DATA_QUALITY_ENFORCER"],
    "opm_regulation_update": ["MARKET_INTELLIGENCE_ANALYST"],
    "database_schema_change": ["DATABASE_PERFORMANCE_ANALYST"],
    
    # System performance degradation
    "agent_accuracy_below_90%": ["ALL_AGENTS"],
    "implementation_failure_rate_above_15%": ["SPECIFIC_AGENT"],
    
    # Technology stack changes
    "postgresql_major_version": ["DATABASE_PERFORMANCE_ANALYST"],
    "llm_model_update": ["ALL_AGENTS"]
}
```

### 3. Quality Monitoring Updates
```python
# Continuous quality assessment triggers TTL refresh
def monitor_agent_effectiveness():
    """Monitor agent performance and trigger TTL updates"""
    agents = get_all_agents()
    
    for agent in agents:
        metrics = get_agent_metrics(agent, days=30)
        
        if metrics.accuracy < 0.90:
            schedule_ttl_update(agent, priority="HIGH", reason="accuracy_degraded")
        elif metrics.implementation_success < 0.85:
            schedule_ttl_update(agent, priority="MEDIUM", reason="implementation_failures")
        elif metrics.feedback_score < 4.0:
            schedule_ttl_update(agent, priority="LOW", reason="user_feedback")

# Runs every 6 hours
*/6 * * * python3 scripts/monitor_agent_effectiveness.py
```

## TTL Update Process

### Phase 1: Automated Detection
```bash
#!/bin/bash
# scripts/check_ttl_expiration.py output

TTL_STATUS_REPORT="$(date +%Y-%m-%d_%H-%M-%S)_ttl_status.md"

echo "# TTL Status Report - $(date)" > "$TTL_STATUS_REPORT"
echo "## Expired Documentation" >> "$TTL_STATUS_REPORT"

# Check each agent's TTL status
for agent in collection_pipeline database_performance data_quality market_intelligence; do
    last_update=$(git log -1 --format="%cd" --date=short "docs/ttl/${agent}_TTL.md")
    days_old=$(( ($(date +%s) - $(date -d "$last_update" +%s)) / 86400 ))
    
    if [ $days_old -gt $TTL_THRESHOLD ]; then
        echo "- **$agent**: $days_old days old (Threshold: $TTL_THRESHOLD)" >> "$TTL_STATUS_REPORT"
        # Trigger update workflow
        schedule_agent_update "$agent" "$days_old"
    fi
done
```

### Phase 2: Research & Validation Phase
```python
# scripts/update_agent_ttl.py
def update_agent_ttl(agent_name, update_trigger):
    """Comprehensive TTL update process"""
    
    # 1. Research current state
    current_state = research_current_environment(agent_name)
    
    # 2. Identify changes since last update
    changes = compare_with_previous_ttl(agent_name, current_state)
    
    # 3. Validate agent performance with current config
    performance_test = run_agent_validation_suite(agent_name)
    
    # 4. Generate updated TTL sections
    updated_sections = []
    
    if changes.tools_changed:
        updated_sections.append(generate_tools_section(current_state.tools))
    
    if changes.templates_outdated or performance_test.output_quality < 0.9:
        updated_sections.append(generate_templates_section(current_state.templates))
    
    if changes.knowledge_stale or performance_test.accuracy < 0.9:
        updated_sections.append(generate_libraries_section(current_state.knowledge))
    
    # 5. Create pull request with updates
    create_ttl_update_pr(agent_name, updated_sections, changes, performance_test)

# Triggered by TTL expiration detection
```

### Phase 3: Automated Testing & Validation
```python
# scripts/validate_ttl_updates.py
def validate_ttl_update(agent_name, updated_ttl):
    """Comprehensive validation of TTL updates"""
    
    validation_results = {
        "tools_validation": validate_tools_accessibility(updated_ttl.tools),
        "templates_testing": test_template_formats(updated_ttl.templates), 
        "knowledge_accuracy": verify_knowledge_base(updated_ttl.libraries),
        "integration_testing": test_agent_integration(agent_name, updated_ttl),
        "performance_benchmarking": benchmark_updated_agent(agent_name)
    }
    
    # All validations must pass for auto-merge
    if all(validation_results.values()):
        return {"status": "APPROVED", "auto_merge": True}
    else:
        return {"status": "NEEDS_REVIEW", "failures": validation_results}

# Runs on every TTL update PR
```

## Specific Update Scenarios

### Scenario 1: USAJobs API Changes
```python
# Webhook from API monitoring service
@app.route('/webhooks/usajobs_api_change', methods=['POST'])
def handle_usajobs_api_change():
    """Handle USAJobs API changes that affect collection agents"""
    
    change_details = request.json
    
    # Immediately invalidate affected agent TTL
    affected_agents = ["COLLECTION_PIPELINE_MONITOR", "DATA_QUALITY_ENFORCER"]
    
    for agent in affected_agents:
        # High priority update - within 24 hours
        schedule_ttl_update(
            agent=agent,
            priority="CRITICAL",
            reason=f"USAJobs API change: {change_details['change_type']}",
            deadline=datetime.now() + timedelta(hours=24)
        )
    
    return {"status": "TTL_UPDATES_SCHEDULED"}
```

### Scenario 2: Database Performance Degradation
```python
# Monitoring integration detects performance issues
def handle_database_performance_alert():
    """Update Database Performance Analyst when performance degrades"""
    
    # Get current performance metrics
    current_metrics = get_database_performance_metrics()
    
    # Compare with TTL documented benchmarks
    ttl_benchmarks = load_ttl_benchmarks("DATABASE_PERFORMANCE_ANALYST")
    
    if current_metrics.query_time > ttl_benchmarks.query_time * 1.5:
        # Performance significantly worse than documented
        schedule_ttl_update(
            agent="DATABASE_PERFORMANCE_ANALYST",
            priority="HIGH", 
            reason="performance_degradation",
            specific_updates=["performance_benchmarks", "optimization_procedures"]
        )

# Triggered by database monitoring alerts
```

### Scenario 3: Agent Accuracy Decline
```python
# Weekly agent effectiveness review
def weekly_agent_review():
    """Review agent performance and trigger TTL updates if needed"""
    
    for agent in ALL_AGENTS:
        # Analyze last 30 days of agent usage
        metrics = analyze_agent_metrics(agent, days=30)
        
        accuracy_trend = calculate_trend(metrics.accuracy_scores)
        implementation_success = metrics.successful_implementations / metrics.total_uses
        
        # Trigger TTL update if performance declining
        if accuracy_trend < -0.05 or implementation_success < 0.85:
            
            # Deep analysis to identify specific TTL sections needing updates
            problem_analysis = diagnose_agent_issues(agent, metrics)
            
            schedule_ttl_update(
                agent=agent,
                priority="MEDIUM",
                reason="performance_decline",
                specific_updates=problem_analysis.outdated_sections,
                metrics=metrics
            )

# Runs every Sunday at 2 AM
0 2 * * 0 python3 scripts/weekly_agent_review.py
```

## TTL Update Implementation Details

### File Structure for TTL Management
```
mcp-agents/
├── scripts/
│   ├── check_ttl_expiration.py      # Daily TTL status checker
│   ├── update_agent_ttl.py          # Core TTL update logic
│   ├── validate_ttl_updates.py      # Update validation suite
│   ├── monitor_agent_effectiveness.py # Performance monitoring
│   └── weekly_agent_review.py       # Weekly effectiveness review
├── config/
│   ├── ttl_schedules.yaml          # TTL expiration schedules
│   ├── update_triggers.yaml        # Event-based update triggers
│   └── validation_criteria.yaml    # Update validation requirements
├── logs/
│   ├── ttl_updates/                # TTL update history
│   ├── agent_performance/          # Agent effectiveness tracking
│   └── validation_results/         # Update validation logs
└── docs/ttl/
    ├── *.md                        # Current TTL documents
    └── archive/                    # Historical TTL versions
```

### Automation Pipeline
```yaml
# .github/workflows/ttl-management.yml
name: TTL Management System

on:
  schedule:
    - cron: '0 2 * * *'  # Daily TTL check
    - cron: '0 2 * * 0'  # Weekly agent review
  webhook:
    types: [usajobs_api_change, database_alert]

jobs:
  check-ttl-expiration:
    runs-on: ubuntu-latest
    steps:
      - name: Check TTL Status
        run: python3 scripts/check_ttl_expiration.py
      
      - name: Schedule Updates
        if: env.TTL_EXPIRED == 'true'
        run: python3 scripts/update_agent_ttl.py
  
  validate-updates:
    needs: check-ttl-expiration
    if: env.TTL_UPDATES_CREATED == 'true'
    runs-on: ubuntu-latest
    steps:
      - name: Validate TTL Updates
        run: python3 scripts/validate_ttl_updates.py
      
      - name: Auto-merge if Valid
        if: env.VALIDATION_PASSED == 'true'
        run: gh pr merge --auto --merge
```

## Success Metrics & Monitoring

### TTL System Health Metrics
```python
TTL_HEALTH_METRICS = {
    "update_frequency": "99% of TTL updates completed within deadline",
    "accuracy_maintenance": ">90% agent accuracy maintained post-update", 
    "automation_success": ">95% of updates completed without manual intervention",
    "documentation_freshness": "<10% of documentation older than TTL threshold",
    "validation_success": ">98% of TTL updates pass automated validation"
}

# Daily monitoring dashboard
def generate_ttl_dashboard():
    """Generate TTL system health dashboard"""
    
    dashboard_data = {
        "expired_docs": count_expired_ttl_docs(),
        "pending_updates": count_pending_ttl_updates(), 
        "update_success_rate": calculate_update_success_rate(days=30),
        "agent_performance_impact": measure_performance_after_updates(),
        "automation_effectiveness": measure_automation_success_rate()
    }
    
    create_ttl_health_dashboard(dashboard_data)

# Updated daily and sent to project management
0 8 * * * python3 scripts/generate_ttl_dashboard.py
```

This system ensures that TTL documentation updates actually happen through:
1. **Automated detection** of expiration and performance issues
2. **Event-driven updates** when external systems change  
3. **Continuous validation** of agent effectiveness
4. **Automated testing** of all updates before deployment
5. **Success tracking** to ensure the system works as intended

The key is making it **completely automated** so updates happen without manual intervention, but with sufficient **validation and monitoring** to ensure quality.