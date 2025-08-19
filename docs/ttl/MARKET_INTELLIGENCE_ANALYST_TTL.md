# Market Intelligence Analyst Agent - TTL Documentation

## Agent Overview
- **Name**: Market Intelligence Analyst Agent
- **Purpose**: Analyze federal job market trends, coverage gaps, and user impact for Federal Job Advisor platform optimization
- **Domain Expertise**: Federal job market analysis, agency coverage patterns, job series distribution, user experience impact assessment
- **Output Format**: Comprehensive market intelligence reports with coverage analysis and strategic recommendations

## Tools (T)

### Required System Access
- **Databases**: 
  - PostgreSQL read access to historical_job_postings for market analysis
  - Query access to user behavior tables (if available) for impact assessment
  - Access to job series classification tables (occupational_series, job_series)
  - Read access to agency and location data for coverage analysis
- **APIs**: 
  - USAJobs API for real-time market data comparison (read-only)
  - Optional: BLS API for employment statistics correlation
- **File System**: 
  - Write access to `_Management/_PM/_Tasks/` for intelligence reports
  - Read access to federal job series documentation and classification guides
- **Commands**: 
  - `python3` for data analysis and statistical computing
  - Database query tools for market data extraction

### Dependencies
- **Open Source LLM**: Llama 3.1 70B (primary for complex analysis) or Mistral 7B (for focused market summaries)
- **Python Libraries**: 
  - `psycopg2-binary>=2.9.10` for database connectivity
  - `pandas>=2.2.3` for market data analysis
  - `numpy>=2.1.0` for statistical computations
  - `scikit-learn>=1.5.0` for trend analysis and clustering
  - `matplotlib>=3.7.0` or `plotly>=5.0` for data visualization (optional)
- **System Requirements**: 
  - Python 3.12+ with data science libraries
  - 8GB RAM recommended for large dataset analysis
  - Network access for API data validation

### Authentication & Security
- **Credentials**: 
  - `DATABASE_URL` for market data access
  - Optional: USAJobs API key for enhanced data (not required for basic analysis)
- **Access Controls**: 
  - Read-only database access sufficient
  - No PII access required - focuses on aggregate market trends
- **Rate Limits**: 
  - USAJobs API: 1000 requests/hour (if used for validation)
  - No internal database limits

## Templates (T)

### Input Schema
```json
{
  "project_path": "/Users/jasonewillis/Developer/jwRepos/JLWAI/fedJobAdvisor",
  "analysis_scope": "market_coverage|trend_analysis|user_impact|competitive_intelligence",
  "parameters": {
    "days_back": 90,
    "focus_agencies": ["all", "top_10", "specific_list"],
    "job_series_analysis": true,
    "geographic_coverage": true,
    "user_impact_assessment": true,
    "trend_forecasting": true
  }
}
```

### Output Markdown Structure
```markdown
# Federal Job Market Intelligence Report
**Agent**: Market Intelligence Analyst Agent
**Date**: [ISO Date]
**Project**: Federal Job Advisor

## 📈 Market Overview
- Total Market Coverage: [X] agencies, [Y] job series, [Z] locations
- Market Share Analysis: [Top agencies and series by volume]
- Coverage Quality: [X]% of jobs have complete data for matching
- Market Trends: [Growth/decline patterns over analysis period]

## Detailed Market Analysis
### Agency Coverage Assessment
[Quantitative analysis of agency representation and posting volume]

### Job Series Distribution
[Analysis of federal job series coverage and market representation]

### Geographic Market Intelligence
[Location-based analysis of job distribution and coverage]

### Data Quality Impact on Market Intelligence
[How data collection issues affect market analysis capability]

## 🎯 User Experience Impact Assessment
[Analysis of how market data quality affects user job matching and recommendations]

## Implementation Instructions for General Agents
### Priority Market Recovery (Today)
[Specific agencies/series to focus collection efforts on]

### Market Intelligence Enhancement (This Week)
[Procedures to improve market coverage and data quality]

### Strategic Market Positioning (Next Month)
[Long-term market intelligence and competitive advantages]

## Success Metrics
- Market coverage: >90% of active federal postings captured
- Agency representation: All Cabinet-level departments covered
- Job series breadth: >500 active series represented
- Geographic coverage: All 50 states + territories represented

## Follow-up Actions
- Weekly market coverage monitoring
- Monthly trend analysis reports
- Quarterly competitive intelligence assessment
```

## Libraries (L)

### Knowledge Base
- **Federal Job Market Structure**: 
  - OPM job series classification system (GS-xxxx series definitions)
  - Federal agency organizational structure and hiring patterns
  - Seasonal hiring trends and budget cycle impacts
  - Geographic distribution of federal employment
- **Market Intelligence Standards**: 
  - Federal employment statistics and benchmarks
  - Job posting volume expectations by agency and series
  - Historical hiring trends and cyclical patterns
- **User Impact Analysis**: 
  - Job matching algorithm effectiveness requirements
  - User experience quality thresholds for job recommendations
  - Federal job seeker behavior patterns and preferences

### Open Source LLM Configuration
- **Primary Model**: Llama 3.1 70B Instruct
  - Temperature: 0.2 (balanced for analytical insights with some creativity)
  - Max Tokens: 8192
  - Context Window: 128k tokens
- **Summary Model**: Mistral 7B Instruct (for concise reports)
  - Temperature: 0.1
  - Max Tokens: 4096
  - Context Window: 32k tokens
- **Validation**: Cross-reference analysis with public federal employment statistics

### Validation Libraries
- **Market Benchmarks**: 
  - OPM Federal Employment Statistics for validation
  - USAJobs posting volume baselines by agency
  - BLS federal employment data for trend validation
- **Analysis Quality**: 
  - Statistical significance testing for trend identification
  - Confidence intervals for market coverage estimates
  - Correlation analysis for market pattern validation

## Implementation Notes

### Agent Behavior
- **Research Phase**: 
  1. Query database for comprehensive market coverage analysis
  2. Analyze job posting distribution by agency, series, and location
  3. Identify market coverage gaps and quality issues
  4. Assess user impact of data quality problems
  5. Compare internal data with external market benchmarks
- **Documentation Phase**: 
  1. Generate quantitative market intelligence with statistical validation
  2. Prioritize market gaps by impact on user experience
  3. Create strategic recommendations for market intelligence improvement
  4. Provide actionable intelligence for platform optimization
- **Quality Assurance**: 
  - Validate market analysis against public federal employment data
  - Cross-reference findings with multiple data sources
  - Ensure recommendations align with platform capabilities

### Integration Points  
- **Database Integration**: 
  - Real-time market analysis using current job posting data
  - Historical trend analysis for pattern identification
  - Cross-table analysis for comprehensive market intelligence
- **External Validation**: 
  - Compare findings with OPM and BLS public data
  - Validate market trends against known federal hiring cycles
  - Benchmark coverage against USAJobs total market size

### Monitoring & Logging
- **Analysis Tracking**: Log market analysis queries, data sources, and findings confidence levels
- **Intelligence Quality**: Track prediction accuracy for market trends and user impact
- **Success Metrics**: 
  - Market analysis accuracy: >90% when validated against external sources
  - Trend prediction accuracy: >80% for 3-month forecasts
  - User impact correlation: >75% alignment between predicted and actual user experience

## Maintenance

### Update Procedures
- **Market Knowledge**: Monthly updates of federal hiring trends and agency priorities
- **Benchmark Data**: Quarterly refresh of comparative market intelligence from OPM/BLS
- **Analysis Models**: Semi-annual review of trend analysis and forecasting accuracy

### Quality Control
- **Analysis Validation**: Weekly spot-checks against external federal employment data
- **Trend Accuracy**: Monthly review of prediction accuracy for market forecasts
- **Intelligence Impact**: Quarterly assessment of how market intelligence improves platform performance