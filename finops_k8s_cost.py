import json

# Simulate a Kubernetes resource report with cost data
def get_k8s_resource_report():
    # In a real scenario, this data would come from a monitoring tool
    # like Prometheus, cloud provider APIs, or a FinOps platform.
    return [
        {"name": "app-frontend-pod", "namespace": "production", "cpu_request": 0.5, "memory_request": 1024, "cost_per_hour": 0.10},
        {"name": "app-backend-pod", "namespace": "production", "cpu_request": 2.0, "memory_request": 4096, "cost_per_hour": 0.40},
        {"name": "db-service-pod", "namespace": "production", "cpu_request": 1.0, "memory_request": 2048, "cost_per_hour": 0.25},
        {"name": "staging-frontend-pod", "namespace": "staging", "cpu_request": 0.25, "memory_request": 512, "cost_per_hour": 0.05},
        {"name": "staging-backend-pod", "namespace": "staging", "cpu_request": 1.0, "memory_request": 2048, "cost_per_hour": 0.20},
        # Example of an underutilized resource (high cost, low request)
        {"name": "dev-test-pod", "namespace": "development", "cpu_request": 4.0, "memory_request": 8192, "cost_per_hour": 0.80}
    ]

def analyze_k8s_costs(resource_report):
    total_cost = 0
    optimization_opportunities = []

    for resource in resource_report:
        # Sum up the total cost
        total_cost += resource['cost_per_hour']

        # Identify potential optimization opportunities
        # Simple heuristic: resources with high cost per hour and potentially
        # over-provisioned requests (e.g., dev/test environments, or known
        # to be underutilized).
        if resource['cost_per_hour'] > 0.5 and resource['namespace'] == 'development':
            optimization_opportunities.append({
                "resource": resource['name'],
                "namespace": resource['namespace'],
                "current_cost_per_hour": resource['cost_per_hour'],
                "reason": "Development environment, potential for rightsizing or scheduling"
            })
        elif resource['cost_per_hour'] > 0.6 and resource['cpu_request'] > 2.0:
             optimization_opportunities.append({
                "resource": resource['name'],
                "namespace": resource['namespace'],
                "current_cost_per_hour": resource['cost_per_hour'],
                "reason": "High CPU request, investigate utilization"
            })

    return total_cost, optimization_opportunities

if __name__ == "__main__":
    print("--- Kubernetes FinOps Cost Analysis ---")

    # 1. Gather cost data (simulated)
    report_data = get_k8s_resource_report()
    print(f"\nCollected data for {len(report_data)} resources.")

    # 2. Analyze costs and identify opportunities
    total_hourly_cost, opportunities = analyze_k8s_costs(report_data)

    print(f"\nTotal estimated hourly cost: ${total_hourly_cost:.2f}")

    # 3. Report optimization opportunities
    if opportunities:
        print("\nPotential Optimization Opportunities:")
        for opp in opportunities:
            print(f"- Resource: {opp['resource']} (Namespace: {opp['namespace']}) - Cost/hr: ${opp['current_cost_per_hour']:.2f} - Reason: {opp['reason']}")
    else:
        print("\nNo immediate optimization opportunities identified based on current heuristics.")

    print("\n--- Analysis Complete ---")
