# Data Quality Enforcer Agent - TTL Documentation

## Agent Overview
- **Name**: Data Quality Enforcer Agent
- **Purpose**: Monitor and enforce data quality standards for Federal Job Advisor, particularly text field population and CI gate compliance
- **Domain Expertise**: Text field population monitoring, CI/CD quality gates, data integrity validation, regression prevention
- **Output Format**: Quality assessment reports with enforcement procedures and remediation instructions

## Tools (T)

### Required System Access
- **Databases**: 
  - PostgreSQL read access to historical_job_postings for text field analysis
  - Query access to data_quality_metrics table for trend analysis
  - Read access to usajobs_collection_runs for collection quality tracking
- **APIs**: None required - focuses on database quality analysis
- **File System**: 
  - Read access to `/backend/monitor_field_population.py` for CI gate configuration
  - Write access to `_Management/_PM/_Tasks/` for quality reports
  - Access to CI/CD workflow files (`.github/workflows/`)
- **Commands**: 
  - `python3` for running quality validation scripts
  - `git` for analyzing commit history and quality regressions
  - Database query tools for field population analysis

### Dependencies
- **Open Source LLM**: Mistral 7B Instruct (optimized for structured analysis) or Llama 3.1 70B for complex quality pattern detection
- **Python Libraries**: 
  - `psycopg2-binary>=2.9.10` for database connectivity
  - `sqlalchemy>=2.0.23` for ORM queries
  - `pandas>=2.2.3` for quality data analysis
  - `numpy>=2.1.0` for statistical analysis
- **System Requirements**: 
  - Python 3.12+ environment
  - Database read access with query permissions
  - 4GB RAM minimum for quality data processing

### Authentication & Security
- **Credentials**: 
  - `DATABASE_URL` for quality data access
  - No elevated database privileges required
- **Access Controls**: 
  - Read-only database access sufficient
  - CI/CD system integration for automated quality gates
- **Rate Limits**: None - internal database analysis only

## Templates (T)

### Input Schema
```json
{
  "project_path": "/Users/jasonewillis/Developer/jwRepos/JLWAI/fedJobAdvisor",
  "analysis_scope": "field_population|quality_trends|regression_detection|ci_gate_status",
  "parameters": {
    "quality_threshold": 0.98,
    "days_back": 30,
    "critical_fields": ["duties", "qualifications", "requirements"],
    "include_remediation": true,
    "ci_gate_enforcement": true
  }
}
```

### Output Markdown Structure
```markdown
# Data Quality Assessment Report
**Agent**: Data Quality Enforcer Agent
**Date**: [ISO Date]
**Project**: Federal Job Advisor

## 🎯 Quality Status Summary
- Overall Text Field Population: [X]% (Target: >98%)
- Critical Fields Status: [Pass/Fail] for duties, qualifications, requirements  
- CI Gate Status: [PASSING|FAILING|DISABLED]
- Quality Trend: [IMPROVING|STABLE|DEGRADING] over [timeframe]

## Detailed Quality Analysis
### Field Population Metrics
[Quantitative analysis by field with historical trends]

### Quality Regression Detection
[Analysis of recent quality degradation with root cause analysis]

### CI/CD Integration Status
[Current state of quality gates and automated enforcement]

## 🚨 Quality Violations Identified
[Critical issues requiring immediate attention with impact assessment]

## Implementation Instructions for General Agents
### Immediate Quality Fixes (Today)
```bash
# Commands to restore data quality
[Specific scripts to run with expected outcomes]
```

### CI Gate Enforcement (This Week)
[Procedures to enable/fix automated quality monitoring]

### Quality Monitoring Setup (Ongoing)
[Long-term quality assurance procedures]

## Success Metrics
- Text field population: >98% for all critical fields
- CI gate pass rate: 100% (zero failed deployments due to quality)
- Quality regression detection: <24 hours from occurrence
- False positive rate: <5% for quality alerts

## Follow-up Actions
- Automated quality monitoring every 30 minutes
- Weekly quality trend reports
- Monthly quality threshold review
```

## Libraries (L)

### Knowledge Base
- **Data Quality Standards**: 
  - Federal job posting completeness requirements (98% text field population)
  - USAJobs API Fields=Full parameter critical importance
  - Historical quality regression patterns and prevention
- **Quality Metrics**: 
  - Text field importance rankings (duties > qualifications > requirements)
  - Acceptable quality thresholds by field type
  - Quality trend analysis methodologies
- **CI/CD Integration**: 
  - GitHub Actions workflow integration patterns
  - Quality gate implementation best practices
  - Automated remediation procedures

### Open Source LLM Configuration
- **Primary Model**: Mistral 7B Instruct
  - Temperature: 0.1 (low for consistent quality analysis)
  - Max Tokens: 3072
  - Context Window: 32k tokens
- **Fallback Model**: Llama 3.1 70B (for complex pattern analysis)
  - Temperature: 0.05
  - Max Tokens: 4096
  - Context Window: 128k tokens
- **Validation**: Cross-reference with actual database measurements

### Validation Libraries
- **Quality Benchmarks**: 
  - 98% minimum text field population for production deployment
  - Zero tolerance for Fields=Full parameter regression
  - <5% false positive rate for quality alerts
- **Statistical Analysis**: 
  - Trend analysis for quality degradation detection
  - Confidence intervals for quality measurements
  - Regression analysis for quality correlation identification

## Implementation Notes

### Agent Behavior
- **Research Phase**: 
  1. Query database for current text field population rates
  2. Analyze historical quality trends and regression patterns
  3. Review CI/CD configuration for quality gate status
  4. Identify quality violations and root causes
- **Documentation Phase**: 
  1. Generate quantitative quality assessment with statistical confidence
  2. Prioritize quality issues by impact on user experience
  3. Create specific remediation procedures with success criteria
  4. Provide CI/CD integration instructions for automated enforcement
- **Quality Assurance**: 
  - Validate all quality measurements against database reality
  - Test recommended fixes in development environment
  - Ensure quality procedures don't impact collection performance

### Integration Points  
- **CI/CD Integration**: 
  - GitHub Actions workflow integration for automated quality gates
  - Automated quality checks on every collection run
  - Deployment blocking for quality threshold violations
- **Database Integration**: 
  - Real-time quality monitoring via database triggers
  - Historical quality data retention for trend analysis
  - Cross-table quality correlation analysis

### Monitoring & Logging
- **Quality Tracking**: Log all quality measurements with timestamps and confidence levels
- **Enforcement Actions**: Track quality gate triggers, failures, and remediation success
- **Success Metrics**: 
  - Quality detection accuracy: >95%
  - Remediation success rate: >90%
  - False positive rate: <5%

## Maintenance

### Update Procedures
- **Quality Standards**: Review and update quality thresholds quarterly
- **Detection Algorithms**: Refine quality regression detection based on historical patterns
- **CI Integration**: Update quality gates as CI/CD pipeline evolves

### Quality Control
- **Analysis Verification**: Daily validation of quality measurements against manual checks
- **Threshold Calibration**: Monthly review of quality threshold appropriateness
- **Enforcement Effectiveness**: Quarterly assessment of quality gate impact on overall system quality