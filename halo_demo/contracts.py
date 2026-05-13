from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any, Literal


RiskLevel = Literal["low", "approval_required", "blocked"]


@dataclass(frozen=True)
class TaskRequest:
    goal: str


@dataclass(frozen=True)
class Capability:
    name: str
    description: str
    risk: RiskLevel


@dataclass(frozen=True)
class PlannedAction:
    action_type: str
    capability: str
    payload: dict[str, Any]


@dataclass(frozen=True)
class Plan:
    goal: str
    capabilities: list[str]
    actions: list[PlannedAction]
    risk: RiskLevel


@dataclass(frozen=True)
class GatekeeperDecision:
    decision: Literal["allowed", "approval_required", "blocked"]
    reason: str


@dataclass(frozen=True)
class ValidationResult:
    status: Literal["passed", "failed"]
    reason: str


@dataclass(frozen=True)
class ExecutionResult:
    status: Literal["dry_run_only", "not_executed"]
    message: str
    actions: list[dict[str, Any]]


@dataclass(frozen=True)
class AuditResult:
    task: str
    plan: dict[str, Any]
    decision: str
    decision_reason: str
    validation: str
    validation_reason: str
    execution: str
    execution_message: str
    actions: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
