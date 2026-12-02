from agent import run_it_agent

# Scenario 1: High CPU → should restart
run_it_agent("Server payment-server-01 is responding very slowly.")

# Scenario 2: Healthy → should report all clear
run_it_agent("Can you check db-node-02? Users reported a lag spike.")

# Scenario 3: Memory leak → should restart or escalate
run_it_agent("auth-service-03 is throwing errors, users can't log in.")

# Scenario 4: Dependency failure → should escalate
run_it_agent("Search is completely broken. Check search-index-09.")

# Scenario 5: Normal → should report all clear
run_it_agent("Routine check on frontend-node-04 please.")
