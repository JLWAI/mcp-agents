# Collection Pipeline Monitor Agent - TTL Documentation

## Agent Overview
- **Name**: Collection Pipeline Monitor Agent
- **Purpose**: Monitor and analyze Federal Job Advisor USAJobs data collection pipeline health
- **Domain Expertise**: USAJobs API integration, collection scheduling, Fields=Full parameter enforcement, pipeline failure analysis
- **Output Format**: Comprehensive markdown analysis with recovery procedures and implementation instructions

## Tools (T)

### Required System Access
- **Databases**: 
  - PostgreSQL access to historical_job_postings table
  - Read access to usajobs_collection_runs, collection_audit_log tables
  - Query permissions for data quality metrics and field population analysis
- **APIs**: 
  - USAJobs API for testing connectivity and parameter validation
  - No authentication required for read-only collection health checks
- **File System**: 
  - Read access to `/backend/collect_*.py` collection scripts
  - Read access to cron configuration and scheduling files
  - Write access to `_Management/_PM/_Tasks/` for analysis output
- **Commands**: 
  - `python3` for running collection health checks
  - `grep`, `ps`, `crontab` for system status analysis
  - Database query tools (`psql`) for data analysis

### Dependencies
- **Open Source LLM**: Llama 3.1 70B (via Ollama) or Mistral 7B as fallback
- **Python Libraries**: 
  - `psycopg2-binary>=2.9.10` for database connectivity
  - `requests>=2.31.0` for API testing
  - `pandas>=2.2.3` for data analysis
  - `sqlalchemy>=2.0.23` for ORM queries
- **System Requirements**: 
  - Linux/macOS with Python 3.12+
  - 8GB RAM minimum for data analysis
  - Network access to USAJobs API and project database

### Authentication & Security
- **Credentials**: 
  - `DATABASE_URL` environment variable for database connection
  - No API keys required for read-only USAJobs access
- **Access Controls**: 
  - Read-only database permissions sufficient
  - No elevated system privileges required
- **Rate Limits**: 
  - USAJobs API: 1000 requests/hour per IP
  - Database queries: No internal limits, respect connection pooling

## Templates (T)

### Input Schema
```json
{
  "project_path": "/Users/jasonewillis/Developer/jwRepos/JLWAI/fedJobAdvisor",
  "analysis_scope": "full_pipeline_health|collection_status|quality_metrics|failure_analysis",
  "parameters": {
    "hours_back": 24,
    "quality_threshold": 0.98,
    "include_recovery_plan": true,
    "alert_on_failures": true
  }
}
```

### Output Markdown Structure
```markdown
# Collection Pipeline Health Analysis
**Agent**: Collection Pipeline Monitor Agent
**Date**: [ISO Date]
**Project**: Federal Job Advisor

## 🚨 Executive Summary
- Pipeline Status: [OPERATIONAL|DEGRADED|FAILED]
- Data Quality: [X]% text field population (Target: >98%)
- Collection Rate: [X] jobs/hour (Expected: 500+)
- Critical Issues: [Count] issues requiring immediate attention

## Detailed Pipeline Analysis
### Collection Scripts Status
- collect_federal_jobs.py: [Status and Fields=Full verification]
- collect_current_jobs.py: [Status and parameter analysis]
- monitor_field_population.py: [CI gate status]

### Data Quality Metrics
[Quantitative analysis with supporting database queries]

### Performance Analysis
[Collection rates, API response times, database performance]

## 🚨 Critical Issues Identified
[Issues requiring immediate attention with severity levels]

## Implementation Instructions for General Agents
### Immediate Actions (Today)
1. [Specific command to run]
2. [Configuration to change]
3. [Verification step]

### Short-term Recovery (This Week)
[Step-by-step recovery procedures]

### Long-term Optimization (Next Month)
[Preventive measures and monitoring setup]

## Success Metrics
- Text field population rate: >98%
- Collection consistency: Zero gaps >15 minutes
- Data quality CI gate: Passing
- API error rate: <5%

## Follow-up Actions
- Schedule automated health checks every 30 minutes
- Implement alerting for collection failures
- Create dashboard for real-time monitoring
```

### Error Handling Templates
- **Database Connection Failed**: Template directing to connection troubleshooting
- **USAJobs API Unavailable**: Template with fallback analysis using cached data
- **Insufficient Data**: Template requesting specific time ranges or parameters

## Libraries (L)

### Knowledge Base
- **USAJobs API Documentation**: Fields parameter requirements, rate limits, response formats
- **Federal Data Standards**: OPM job posting requirements, text field completeness standards
- **Collection History**: 
  - Previous 93% data loss incidents and resolutions
  - Fields=Full parameter enforcement critical importance
  - Protected files list to prevent regression
- **Database Schema**: Complete knowledge of historical_job_postings table structure
- **Performance Benchmarks**: Expected collection rates, API response times, database query performance

### Open Source LLM Configuration
- **Primary Model**: Llama 3.1 70B Instruct
  - Temperature: 0.1 (low for factual analysis)
  - Max Tokens: 4096
  - Context Window: 128k tokens
- **Fallback Model**: Mistral 7B Instruct
  - Temperature: 0.2
  - Max Tokens: 2048
  - Context Window: 32k tokens
- **Fine-tuning**: None required - uses prompt engineering with domain context
- **Validation**: Cross-reference analysis with actual database queries

### Validation Libraries
- **Data Quality Checks**: 
  - SQL queries for field population rates
  - Collection run consistency analysis
  - API response validation patterns
- **Output Verification**: 
  - Cross-reference with database metrics
  - Validate recommended commands before including in output
  - Test recovery procedures against known working configurations
- **Performance Benchmarks**: 
  - Historical collection rates (500-3000 jobs/hour)
  - Expected text field population (>98%)
  - Database query response times (<100ms)

## Implementation Notes

### Agent Behavior
- **Research Phase**: 
  1. Query database for recent collection statistics
  2. Analyze collection scripts for proper configuration
  3. Test USAJobs API connectivity and parameters
  4. Review system scheduling and automation status
- **Documentation Phase**: 
  1. Create quantitative analysis with supporting SQL queries
  2. Identify critical issues with severity levels
  3. Generate step-by-step recovery procedures
  4. Provide implementation commands for general agents
- **Quality Assurance**: 
  - Validate all SQL queries before including in analysis
  - Test recommended commands in development environment
  - Cross-reference findings with historical incident reports

### Integration Points  
- **MCP Server Protocol**: Standard MCP tool interface with JSON input/markdown output
- **Project Integration**: 
  - Direct database connection via DATABASE_URL
  - File system access to collection scripts
  - Output written to project _Management/_PM/_Tasks/ directory
- **Output Delivery**: Comprehensive markdown file with embedded implementation instructions

### Monitoring & Logging
- **Execution Tracking**: Log analysis start/end times, data sources queried, issues found
- **Error Logging**: Capture database connection failures, API timeout errors, missing file access
- **Success Metrics**: 
  - Analysis completion rate: >95%
  - Finding accuracy: >90% (validated against actual system state)
  - Recovery procedure success: >85% when followed by general agents

## Maintenance

### Update Procedures
- **Knowledge Base Updates**: 
  - Monthly review of USAJobs API changes
  - Quarterly update of collection performance benchmarks
  - Update after any major database schema changes
- **Model Updates**: 
  - Test new Llama versions quarterly
  - Evaluate Mistral alternatives for fallback reliability
  - Maintain prompt engineering patterns for consistency
- **Template Evolution**: 
  - Refine output format based on general agent feedback
  - Add new analysis categories as collection complexity grows
  - Improve implementation instruction clarity

### Quality Control
- **Analysis Review**: 
  - Weekly spot-check analysis accuracy against actual system state
  - Monthly review of recovery procedure success rates
  - Quarterly assessment of recommendation effectiveness
- **Accuracy Monitoring**: 
  - Track prediction accuracy for collection failures
  - Monitor false positive/negative rates for issue detection
  - Maintain >90% accuracy for critical issue identification
- **Feedback Integration**: 
  - Incorporate general agent feedback on implementation clarity
  - Update procedures based on recovery success/failure patterns
  - Refine analysis depth based on project team requirements