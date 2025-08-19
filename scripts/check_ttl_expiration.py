#!/usr/bin/env python3
"""
TTL Expiration Checker
Monitors agent documentation TTL status and triggers updates when needed.
"""

import os
import sys
import json
import yaml
import datetime
import subprocess
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class TTLStatus:
    agent_name: str
    last_updated: datetime.datetime
    days_old: int
    ttl_threshold: int
    status: str  # "FRESH", "STALE", "EXPIRED"
    update_priority: str  # "LOW", "MEDIUM", "HIGH", "CRITICAL"

class TTLManager:
    def __init__(self, base_path: str = "."):
        self.base_path = Path(base_path)
        self.ttl_config = self.load_ttl_config()
        self.agents = self.discover_agents()
    
    def load_ttl_config(self) -> Dict:
        """Load TTL configuration from config file"""
        config_path = self.base_path / "config" / "ttl_schedules.yaml"
        
        # Default TTL configuration if file doesn't exist
        default_config = {
            "knowledge_base": 30,
            "tool_requirements": 90, 
            "template_formats": 180,
            "validation_benchmarks": 60,
            "llm_configurations": 120,
            "default_agent_ttl": 60
        }
        
        if config_path.exists():
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        else:
            # Create default config file
            config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(config_path, 'w') as f:
                yaml.dump(default_config, f)
            return default_config
    
    def discover_agents(self) -> List[str]:
        """Discover all agent TTL documents"""
        ttl_dir = self.base_path / "docs" / "ttl"
        if not ttl_dir.exists():
            return []
        
        agents = []
        for ttl_file in ttl_dir.glob("*_TTL.md"):
            if ttl_file.name != "TTL_TEMPLATE.md":
                agent_name = ttl_file.stem.replace("_TTL", "")
                agents.append(agent_name)
        
        return agents
    
    def get_file_last_updated(self, file_path: Path) -> datetime.datetime:
        """Get last git commit date for a file"""
        try:
            result = subprocess.run([
                "git", "log", "-1", "--format=%cd", "--date=iso-strict", str(file_path)
            ], capture_output=True, text=True, cwd=self.base_path)
            
            if result.returncode == 0 and result.stdout.strip():
                return datetime.datetime.fromisoformat(result.stdout.strip().replace('Z', '+00:00'))
            else:
                # Fallback to file modification time
                return datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
        except Exception:
            # Ultimate fallback
            return datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
    
    def check_agent_ttl_status(self, agent_name: str) -> TTLStatus:
        """Check TTL status for a specific agent"""
        ttl_file = self.base_path / "docs" / "ttl" / f"{agent_name}_TTL.md"
        
        if not ttl_file.exists():
            return TTLStatus(
                agent_name=agent_name,
                last_updated=datetime.datetime.min,
                days_old=999999,
                ttl_threshold=self.ttl_config.get("default_agent_ttl", 60),
                status="MISSING",
                update_priority="CRITICAL"
            )
        
        last_updated = self.get_file_last_updated(ttl_file)
        days_old = (datetime.datetime.now(last_updated.tzinfo) - last_updated).days
        ttl_threshold = self.ttl_config.get("default_agent_ttl", 60)
        
        # Determine status and priority
        if days_old <= ttl_threshold * 0.7:
            status = "FRESH"
            priority = "LOW"
        elif days_old <= ttl_threshold:
            status = "STALE"
            priority = "MEDIUM"
        elif days_old <= ttl_threshold * 1.5:
            status = "EXPIRED"
            priority = "HIGH"
        else:
            status = "CRITICAL"
            priority = "CRITICAL"
        
        return TTLStatus(
            agent_name=agent_name,
            last_updated=last_updated,
            days_old=days_old,
            ttl_threshold=ttl_threshold,
            status=status,
            update_priority=priority
        )
    
    def check_all_agents(self) -> List[TTLStatus]:
        """Check TTL status for all agents"""
        return [self.check_agent_ttl_status(agent) for agent in self.agents]
    
    def generate_ttl_report(self, statuses: List[TTLStatus]) -> str:
        """Generate TTL status report"""
        report_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = f"""# TTL Status Report - {report_time}

## Summary
- **Total Agents**: {len(statuses)}
- **Fresh Documentation**: {sum(1 for s in statuses if s.status == 'FRESH')}
- **Stale Documentation**: {sum(1 for s in statuses if s.status == 'STALE')}
- **Expired Documentation**: {sum(1 for s in statuses if s.status == 'EXPIRED')}
- **Critical Updates Needed**: {sum(1 for s in statuses if s.status == 'CRITICAL')}

## Agent Status Details

| Agent | Last Updated | Days Old | Threshold | Status | Priority |
|-------|-------------|----------|-----------|--------|----------|
"""
        
        for status in sorted(statuses, key=lambda x: x.days_old, reverse=True):
            last_updated = status.last_updated.strftime("%Y-%m-%d")
            report += f"| {status.agent_name} | {last_updated} | {status.days_old} | {status.ttl_threshold} | {status.status} | {status.update_priority} |\n"
        
        # Add action items
        expired_agents = [s for s in statuses if s.status in ['EXPIRED', 'CRITICAL']]
        if expired_agents:
            report += f"\n## ⚠️ Immediate Action Required\n\n"
            for status in expired_agents:
                report += f"- **{status.agent_name}**: {status.days_old} days old (Priority: {status.update_priority})\n"
        
        return report
    
    def save_report(self, report: str) -> Path:
        """Save TTL report to logs directory"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_file = self.base_path / "logs" / "ttl_updates" / f"ttl_status_{timestamp}.md"
        report_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(report_file, 'w') as f:
            f.write(report)
        
        return report_file
    
    def schedule_updates(self, statuses: List[TTLStatus]) -> None:
        """Schedule TTL updates for expired documentation"""
        updates_needed = [s for s in statuses if s.status in ['EXPIRED', 'CRITICAL']]
        
        if not updates_needed:
            print("✅ All TTL documentation is current")
            return
        
        print(f"📋 Scheduling {len(updates_needed)} TTL updates:")
        
        for status in updates_needed:
            print(f"  - {status.agent_name}: {status.days_old} days old (Priority: {status.update_priority})")
            
            # Create update job file
            update_job = {
                "agent": status.agent_name,
                "priority": status.update_priority,
                "reason": "ttl_expiration",
                "days_old": status.days_old,
                "scheduled_time": datetime.datetime.now().isoformat(),
                "deadline": (datetime.datetime.now() + datetime.timedelta(
                    days=1 if status.update_priority == "CRITICAL" else 7
                )).isoformat()
            }
            
            job_file = self.base_path / "logs" / "ttl_updates" / f"update_job_{status.agent_name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            job_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(job_file, 'w') as f:
                json.dump(update_job, f, indent=2)
        
        # Set environment variable for GitHub Actions
        if os.getenv('GITHUB_ACTIONS'):
            print(f"::set-output name=ttl_expired::true")
            print(f"::set-output name=updates_needed::{len(updates_needed)}")

def main():
    """Main TTL check execution"""
    ttl_manager = TTLManager()
    
    print("🔍 Checking TTL status for all agents...")
    statuses = ttl_manager.check_all_agents()
    
    print("📊 Generating TTL report...")
    report = ttl_manager.generate_ttl_report(statuses)
    report_file = ttl_manager.save_report(report)
    
    print(f"📄 TTL report saved: {report_file}")
    
    # Print summary to console
    expired_count = sum(1 for s in statuses if s.status in ['EXPIRED', 'CRITICAL'])
    if expired_count > 0:
        print(f"⚠️  {expired_count} agent(s) need TTL updates")
        ttl_manager.schedule_updates(statuses)
    else:
        print("✅ All agent documentation is current")
    
    # Always print the report for GitHub Actions / cron visibility
    print("\n" + "="*50)
    print(report)

if __name__ == "__main__":
    main()