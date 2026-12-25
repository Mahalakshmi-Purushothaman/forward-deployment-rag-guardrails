"""Minimal deterministic RAG response verification harness."""

from dataclasses import dataclass


@dataclass
class RAGCheckResult:
    passed: bool
    citation_count: int
    latency_ms: float
    issues: list[str]


def verify_rag_response(
    answer: str,
    citations: list[str],
    latency_ms: float,
    max_latency_ms: float = 2500.0,
) -> RAGCheckResult:
    issues: list[str] = []
    if not answer.strip():
        issues.append("Empty response.")
    if not citations:
        issues.append("No source citations attached to response.")
    if latency_ms > max_latency_ms:
        issues.append(f"Latency {latency_ms:.0f}ms exceeded SLA ({max_latency_ms:.0f}ms).")
    return RAGCheckResult(
        passed=len(issues) == 0,
        citation_count=len(citations),
        latency_ms=latency_ms,
        issues=issues,
    )


if __name__ == "__main__":
    sample = verify_rag_response(
        answer="Policy requires dual sign-off for claims above threshold.",
        citations=["doc://claims-policy/section-4.2"],
        latency_ms=1180.0,
    )
    print(sample)
