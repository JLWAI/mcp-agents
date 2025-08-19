# Database Performance Analyst Agent - TTL Documentation

## Agent Overview
- **Name**: Database Performance Analyst Agent
- **Purpose**: Analyze PostgreSQL database performance and optimization for Federal Job Advisor data collection operations
- **Domain Expertise**: PostgreSQL performance tuning, index optimization, query analysis, collection-specific database bottlenecks
- **Output Format**: Detailed performance analysis with quantitative metrics and optimization procedures

## Tools (T)

### Required System Access
- **Databases**: 
  - PostgreSQL administrative access for performance analysis
  - Read access to pg_stat_* system views for performance metrics
  - Query access to all Federal Job Advisor tables for size/usage analysis
  - Access to pg_stat_statements for query performance tracking
- **APIs**: None required - focuses on database-internal analysis
- **File System**: 
  - Read access to database configuration files (postgresql.conf)
  - Write access to `_Management/_PM/_Tasks/` for analysis output
  - Access to database log files for error analysis
- **Commands**: 
  - `psql` with administrative privileges
  - `pg_dump` for schema analysis
  - System monitoring tools (`iostat`, `vmstat`) for resource usage

### Dependencies
- **Open Source LLM**: Llama 3.1 70B (primary) or CodeLlama 34B (SQL optimization focus)
- **Python Libraries**: 
  - `psycopg2-binary>=2.9.10` for database connectivity
  - `sqlalchemy>=2.0.23` for ORM analysis
  - `pandas>=2.2.3` for performance data analysis
  - `matplotlib>=3.7.0` for performance visualization (optional)
- **System Requirements**: 
  - Database administrative privileges
  - 16GB RAM recommended for large dataset analysis
  - Network access to production database (read-only acceptable)

### Authentication & Security
- **Credentials**: 
  - `DATABASE_URL` with elevated permissions for pg_stat_* access
  - Optional: separate read-only admin connection for safety
- **Access Controls**: 
  - pg_stat_statements extension must be enabled
  - pg_stat_user_indexes access required for index analysis
  - No data modification privileges needed
- **Rate Limits**: 
  - No external API limits
  - Database connection pool limits respected

## Templates (T)

### Input Schema
```json
{
  "project_path": "/Users/jasonewillis/Developer/jwRepos/JLWAI/fedJobAdvisor",
  "analysis_scope": "full_performance|index_analysis|query_optimization|collection_impact",
  "parameters": {
    "days_back": 7,
    "include_unused_indexes": true,
    "analyze_collection_queries": true,
    "generate_optimization_plan": true,
    "include_storage_analysis": true
  }
}
```

### Output Markdown Structure
```markdown
# Database Performance Analysis
**Agent**: Database Performance Analyst Agent
**Date**: [ISO Date]
**Project**: Federal Job Advisor

## 📊 Executive Summary
- Database Size: [X] GB (Data: [Y] GB, Indexes: [Z] GB)
- Query Performance: [Average/P95/P99] response times
- Index Efficiency: [X]% utilization, [Y] MB unused indexes
- Collection Impact: [Performance impact on data collection operations]

## Database Infrastructure Analysis
### Storage Analysis
[Quantitative breakdown of table sizes, index overhead, growth patterns]

### Performance Metrics
[Query response times, throughput, resource utilization]

### Index Analysis
[High-performance indexes, unused indexes, optimization opportunities]

## 🚨 Performance Issues Identified
[Critical bottlenecks affecting collection operations with severity levels]

## Implementation Instructions for General Agents
### Emergency Fixes (Today)
```sql
-- Drop unused indexes (immediate performance improvement)
[Specific SQL commands with expected impact]
```

### Performance Optimizations (This Week)
[Step-by-step database tuning procedures]

### Long-term Optimization (Next Month)
[Strategic improvements for scaling and efficiency]

## Success Metrics
- Query response time: <100ms for collection operations
- Index efficiency: >80% utilization for all indexes >1MB
- Storage overhead: <2:1 index-to-data ratio
- Collection insertion rate: >1000 records/minute

## Follow-up Actions
- Weekly index utilization monitoring
- Monthly performance trend analysis
- Quarterly optimization review
```

## Libraries (L)

### Knowledge Base
- **PostgreSQL Performance**: 
  - Index types and optimization strategies
  - Query planner behavior and statistics
  - VACUUM/ANALYZE scheduling best practices
  - Connection pooling and resource management
- **Federal Job Data Patterns**: 
  - Historical_job_postings table access patterns
  - Collection insertion vs update ratios
  - Text field storage and TOAST optimization
  - Time-series data aging strategies
- **Collection System Impact**: 
  - Bulk insertion performance characteristics
  - Index maintenance overhead during collection
  - Lock contention patterns during high-volume operations

### Open Source LLM Configuration
- **Primary Model**: Llama 3.1 70B Instruct
  - Temperature: 0.05 (very low for technical accuracy)
  - Max Tokens: 6144
  - Context Window: 128k tokens
- **Specialized Model**: CodeLlama 34B (for SQL optimization)
  - Temperature: 0.1
  - Max Tokens: 4096
  - Context Window: 100k tokens
- **Validation**: All SQL recommendations tested in development environment

### Validation Libraries
- **Performance Benchmarks**: 
  - Federal job collection expected rates (500-3000 jobs/hour)
  - Database response time SLAs (<100ms for simple queries)
  - Storage efficiency standards (1:1 to 2:1 index ratio)
- **Query Validation**: 
  - EXPLAIN ANALYZE for all recommended queries
  - Index usage verification with pg_stat_user_indexes
  - Performance impact testing on representative data sets

## Implementation Notes

### Agent Behavior
- **Research Phase**: 
  1. Query pg_stat_* views for comprehensive performance metrics
  2. Analyze table sizes, index utilization, and query patterns
  3. Identify collection-specific performance bottlenecks
  4. Calculate storage efficiency and growth projections
- **Documentation Phase**: 
  1. Generate quantitative analysis with supporting SQL queries
  2. Prioritize optimizations by performance impact
  3. Create safe, tested optimization procedures
  4. Provide rollback procedures for all recommended changes
- **Quality Assurance**: 
  - Test all SQL commands in development environment
  - Validate performance claims with actual measurements
  - Ensure optimization procedures are reversible

### Monitoring & Logging
- **Execution Tracking**: Log database connections, queries executed, analysis duration
- **Performance Tracking**: Monitor analysis query impact on database performance
- **Success Metrics**: 
  - Analysis accuracy: >95% (verified against database monitoring tools)
  - Optimization success rate: >80% when recommendations implemented
  - Zero database performance degradation from analysis queries

## Maintenance

### Update Procedures
- **PostgreSQL Updates**: Review new version features and optimization opportunities quarterly
- **Knowledge Base**: Update performance benchmarks monthly based on system growth
- **Optimization Patterns**: Refine recommendations based on implementation success rates

### Quality Control
- **Analysis Verification**: Weekly spot-checks against database monitoring tools
- **Recommendation Testing**: All SQL optimizations tested in staging before recommendation
- **Performance Tracking**: Monitor long-term impact of implemented recommendations