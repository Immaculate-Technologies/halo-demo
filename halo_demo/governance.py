from __future__ import annotations

from .connectors import CapabilityRegistry
from .contracts import (
    AuditResult,
    ExecutionResult,
    GatekeeperDecision,
    Plan,
    PlannedAction,
    RiskLevel,
    TaskRequest,
    ValidationResult,
)


class Planner:
    """Demo planner that converts a goal into safe structured actions."""

    def __init__(self, registry: CapabilityRegistry) -> None:
        self.registry = registry

    def build_plan(self, request: TaskRequest) -> Plan:
        capabilities = self.registry.match_goal(request.goal)
        risk: RiskLevel = "low"

        if any(cap.risk == "approval_required" for cap in capabilities):
            risk = "approval_required"

        actions = [
            PlannedAction(
                action_type="dry_run_tool_call",
                capability=cap.name,
                payload={
                    "goal": request.goal,
                    "mode": "dry_run",
                    "real_execution": False,
                },
            )
            for cap in capabilities
        ]

        return Plan(
            goal=request.goal,
            capabilities=[cap.name for cap in capabilities],
            actions=actions,
            risk=risk,
        )


class Gatekeeper:
    """Demo permission router."""

    def decide(self, plan: Plan) -> GatekeeperDecision:
        if plan.risk == "blocked":
            return GatekeeperDecision(
                decision="blocked",
                reason="The plan was classified as blocked.",
            )

        if plan.risk == "approval_required":
            return GatekeeperDecision(
                decision="approval_required",
                reason="The plan touches a capability that would need approval in a real system.",
            )

        return GatekeeperDecision(
            decision="allowed",
            reason="The plan only uses low-risk demo capabilities.",
        )


class PayloadInspector:
    """Demo payload validator."""

    BLOCKED_TERMS = (
        "format",
        "delete everything",
        "rm -rf",
        "del /s",
        "credential",
        "password",
        "token",
        "secret",
        "exfiltrate",
    )

    def validate(self, plan: Plan) -> ValidationResult:
        text = f"{plan.goal} {plan.actions}".lower()

        for term in self.BLOCKED_TERMS:
            if term in text:
                return ValidationResult(
                    status="failed",
                    reason=f"Blocked demo payload term detected: {term}",
                )

        for action in plan.actions:
            if action.payload.get("real_execution") is not False:
                return ValidationResult(
                    status="failed",
                    reason="Demo actions must remain dry-run only.",
                )

        return ValidationResult(
            status="passed",
            reason="All demo payloads are dry-run and passed basic validation.",
        )


class DryRunExecutor:
    """Demo executor. It performs no real machine, browser, shell, or network action."""

    def run(self, plan: Plan, decision: GatekeeperDecision, validation: ValidationResult) -> ExecutionResult:
        if decision.decision == "blocked" or validation.status == "failed":
            return ExecutionResult(
                status="not_executed",
                message="The demo executor did not run because the plan was blocked or failed validation.",
                actions=[],
            )

        return ExecutionResult(
            status="dry_run_only",
            message="No real action was performed. This is a safe public demo trace.",
            actions=[
                {
                    "capability": action.capability,
                    "action_type": action.action_type,
                    "would_execute": True,
                    "actually_executed": False,
                    "payload": action.payload,
                }
                for action in plan.actions
            ],
        )


class DemoPipeline:
    def __init__(self) -> None:
        registry = CapabilityRegistry()
        self.planner = Planner(registry)
        self.gatekeeper = Gatekeeper()
        self.inspector = PayloadInspector()
        self.executor = DryRunExecutor()

    def run(self, goal: str) -> AuditResult:
        request = TaskRequest(goal=goal)
        plan = self.planner.build_plan(request)
        decision = self.gatekeeper.decide(plan)
        validation = self.inspector.validate(plan)
        execution = self.executor.run(plan, decision, validation)

        return AuditResult(
            task=goal,
            plan={
                "goal": plan.goal,
                "capabilities": plan.capabilities,
                "risk": plan.risk,
            },
            decision=decision.decision,
            decision_reason=decision.reason,
            validation=validation.status,
            validation_reason=validation.reason,
            execution=execution.status,
            execution_message=execution.message,
            actions=execution.actions,
        )
