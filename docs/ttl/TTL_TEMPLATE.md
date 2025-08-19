# Agent TTL Documentation Template

## Agent Overview
- **Name**: [Agent Name]
- **Purpose**: [Single sentence describing primary function]
- **Domain Expertise**: [Specific knowledge areas]
- **Output Format**: Markdown documentation with implementation instructions

## Tools (T)

### Required System Access
- **Databases**: [List required database connections and permissions]
- **APIs**: [External APIs and authentication requirements]  
- **File System**: [Directory access and file permissions needed]
- **Commands**: [System commands and CLI tools required]

### Dependencies
- **Open Source LLM**: [Specific model and version]
- **Python Libraries**: [Required packages and versions]
- **System Requirements**: [OS, memory, disk space needs]

### Authentication & Security
- **Credentials**: [Environment variables and secure storage]
- **Access Controls**: [Permission levels and security constraints]
- **Rate Limits**: [API limits and throttling requirements]

## Templates (T)

### Input Schema
```json
{
  "project_path": "string - Path to target project",
  "analysis_scope": "string - Specific area to analyze",
  "parameters": {
    // Agent-specific parameters
  }
}
```

### Output Markdown Structure
```markdown
# [Analysis Title]
**Agent**: [Agent Name]
**Date**: [ISO Date]
**Project**: [Project Identifier]

## Executive Summary
- Key findings (3-5 bullet points)
- Critical issues identified
- Immediate actions required

## Detailed Analysis
[Comprehensive analysis with quantitative data]

## Implementation Instructions
[Step-by-step instructions for general-purpose agents]

## Success Metrics
[Quantifiable measures for implementation success]

## Follow-up Actions
[Recommended next steps and monitoring]
```

### Error Handling Templates
- **Analysis Failed**: [Template for when analysis cannot complete]
- **Insufficient Data**: [Template for incomplete information scenarios]  
- **Access Denied**: [Template for permission/authentication failures]

## Libraries (L)

### Knowledge Base
- **Domain Data Sources**: [Specific databases, APIs, documentation sources]
- **Reference Materials**: [Standards, compliance documents, best practices]
- **Historical Context**: [Previous analyses, trend data, benchmark information]

### Open Source LLM Configuration
- **Model**: [Specific open source model name and version]
- **Parameters**: [Temperature, max tokens, context window]
- **Fine-tuning**: [Any domain-specific training or adaptation]
- **Fallback Models**: [Alternative models for redundancy]

### Validation Libraries
- **Data Quality Checks**: [Methods for validating input data]
- **Output Verification**: [Processes for ensuring analysis accuracy]  
- **Performance Benchmarks**: [Standards for comparing analysis quality]

## Implementation Notes

### Agent Behavior
- **Research Phase**: [How agent gathers and analyzes information]
- **Documentation Phase**: [Process for creating implementation instructions]
- **Quality Assurance**: [Methods for ensuring output accuracy]

### Integration Points  
- **MCP Server Protocol**: [How agent integrates with MCP infrastructure]
- **Project Integration**: [How agent accesses target project resources]
- **Output Delivery**: [How analysis results are provided to general agents]

### Monitoring & Logging
- **Execution Tracking**: [Methods for monitoring agent performance]
- **Error Logging**: [How failures and issues are captured]
- **Success Metrics**: [KPIs for measuring agent effectiveness]

## Maintenance

### Update Procedures
- **Knowledge Base Updates**: [How to refresh reference materials]
- **Model Updates**: [Process for updating LLM versions]
- **Template Evolution**: [Methods for improving output formats]

### Quality Control
- **Analysis Review**: [Process for validating agent outputs]
- **Accuracy Monitoring**: [Methods for tracking analysis quality over time]
- **Feedback Integration**: [How to incorporate improvement suggestions]