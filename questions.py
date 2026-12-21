# Original, role-aligned mock interview questions.
# Topic selection informed by O*NET and Microsoft Learn; wording and answers authored for this project.
# Reference links: https://www.onetonline.org/link/summary/15-1252.00
# https://www.onetonline.org/link/summary/15-2051.00
# https://learn.microsoft.com/en-us/training/paths/get-started-data-engineering/
QUESTIONS = {
  "Software Developer": [
    {
      "id": "software_developer_1",
      "question": "Explain process versus thread and when threads need synchronization.",
      "reference": "Each process has its own address space. Threads of one process share memory but have separate stacks. Shared state needs synchronization to prevent race conditions.",
      "concepts": [
        "address space",
        "share memory",
        "synchronization",
        "race conditions"
      ]
    },
    {
      "id": "software_developer_2",
      "question": "How does binary search work and what complexity does it have?",
      "reference": "Binary search operates on sorted data. Compare the middle element and discard half the range each iteration. Time is O(log n) and iterative auxiliary space is O(1).",
      "concepts": [
        "sorted",
        "middle",
        "half",
        "O(log n)"
      ]
    },
    {
      "id": "software_developer_3",
      "question": "Compare a hash map and a balanced search tree.",
      "reference": "A hash map provides average O(1) lookup and depends on a hash function and collision handling. A balanced search tree offers O(log n) lookup and keeps keys ordered.",
      "concepts": [
        "hash",
        "collision",
        "O(1)",
        "O(log n)",
        "ordered"
      ]
    },
    {
      "id": "software_developer_4",
      "question": "Describe a race condition and one way to prevent it.",
      "reference": "A race condition occurs when concurrent operations depend on uncontrolled interleaving of shared state. Use mutex locks or atomic operations to protect the critical section.",
      "concepts": [
        "concurrent",
        "shared",
        "mutex",
        "atomic",
        "critical section"
      ]
    },
    {
      "id": "software_developer_5",
      "question": "What happens when a SQL database transaction is rolled back?",
      "reference": "Rollback discards uncommitted changes and restores transactional consistency. ACID atomicity ensures an entire transaction succeeds or fails together.",
      "concepts": [
        "uncommitted",
        "atomicity",
        "ACID",
        "transaction"
      ]
    },
    {
      "id": "software_developer_6",
      "question": "How would you detect a cycle in a linked list?",
      "reference": "Use Floyd's slow and fast pointers. Move slow one step and fast two steps; if they meet before reaching null there is a cycle. The method uses O(n) time and O(1) space.",
      "concepts": [
        "slow",
        "fast",
        "pointers",
        "cycle",
        "O(1)"
      ]
    },
    {
      "id": "software_developer_7",
      "question": "Explain how a stack differs from a queue and give a use case.",
      "reference": "A stack is LIFO, meaning last in first out, useful for function calls or undo. A queue is FIFO, first in first out, useful for breadth-first search or scheduling.",
      "concepts": [
        "LIFO",
        "FIFO",
        "stack",
        "queue",
        "breadth-first"
      ]
    },
    {
      "id": "software_developer_8",
      "question": "What is the difference between an interface and an abstract class?",
      "reference": "An interface defines a contract of methods or behavior. An abstract class can provide shared implementation and state in addition to abstract methods. Exact inheritance rules depend on the language.",
      "concepts": [
        "interface",
        "contract",
        "abstract class",
        "implementation",
        "state"
      ]
    }
  ],
  "Frontend Developer": [
    {
      "id": "frontend_developer_1",
      "question": "How do semantic HTML elements improve web applications?",
      "reference": "Semantic HTML uses meaningful elements such as header, nav, main and button. It improves accessibility, keyboard support and document structure for assistive technologies.",
      "concepts": [
        "semantic",
        "accessibility",
        "keyboard",
        "button",
        "structure"
      ]
    },
    {
      "id": "frontend_developer_2",
      "question": "Explain the difference between event bubbling and event capturing.",
      "reference": "In event capturing an event travels from ancestor toward target. Bubbling travels from target up to ancestors. Event listeners can control propagation and use delegation.",
      "concepts": [
        "capturing",
        "bubbling",
        "target",
        "propagation",
        "delegation"
      ]
    },
    {
      "id": "frontend_developer_3",
      "question": "How would you make a responsive layout for mobile and desktop?",
      "reference": "Use flexible CSS grid or flexbox, relative sizing, media queries and a mobile-first approach. Test viewport widths and avoid fixed overflow.",
      "concepts": [
        "grid",
        "flexbox",
        "media queries",
        "mobile-first",
        "viewport"
      ]
    },
    {
      "id": "frontend_developer_4",
      "question": "What is the purpose of React keys when rendering a list?",
      "reference": "Stable unique keys help React reconcile list items across renders. Avoid array indices for lists that can be reordered because component state may be reused incorrectly.",
      "concepts": [
        "unique",
        "reconcile",
        "state",
        "indices",
        "reordered"
      ]
    },
    {
      "id": "frontend_developer_5",
      "question": "How can you improve a slow-loading frontend page?",
      "reference": "Measure bottlenecks, compress assets, lazy load images, split JavaScript bundles, cache static content and reduce unnecessary rendering.",
      "concepts": [
        "measure",
        "lazy",
        "cache",
        "bundle",
        "rendering"
      ]
    },
    {
      "id": "frontend_developer_6",
      "question": "What causes a CORS error and how do you resolve it?",
      "reference": "Browsers enforce a same-origin policy. Cross-origin requests need suitable server CORS headers, including Access-Control-Allow-Origin and sometimes a preflight OPTIONS response. The API server must permit the origin.",
      "concepts": [
        "same-origin",
        "headers",
        "origin",
        "preflight",
        "OPTIONS"
      ]
    },
    {
      "id": "frontend_developer_7",
      "question": "Explain debouncing versus throttling for UI events.",
      "reference": "Debouncing delays a function until events have stopped for a specified interval, useful for search input. Throttling limits how frequently a function runs during repeated events, useful for scrolling.",
      "concepts": [
        "debouncing",
        "throttling",
        "interval",
        "search",
        "scroll"
      ]
    },
    {
      "id": "frontend_developer_8",
      "question": "What are Core Web Vitals and how would you improve one?",
      "reference": "Core Web Vitals include LCP for loading, INP for responsiveness and CLS for visual stability. Optimize images and rendering, reduce long JavaScript tasks, and reserve layout space.",
      "concepts": [
        "LCP",
        "INP",
        "CLS",
        "images",
        "layout"
      ]
    }
  ],
  "Backend Developer": [
    {
      "id": "backend_developer_1",
      "question": "What do GET, POST, PUT and DELETE generally mean in a REST API?",
      "reference": "GET retrieves a resource, POST creates or submits, PUT replaces a resource and DELETE removes one. Choose appropriate HTTP status codes.",
      "concepts": [
        "GET",
        "POST",
        "PUT",
        "DELETE",
        "status codes"
      ]
    },
    {
      "id": "backend_developer_2",
      "question": "How do authentication and authorization differ?",
      "reference": "Authentication verifies who a user is, while authorization controls what the identified user is permitted to access. Enforce both on the server.",
      "concepts": [
        "authentication",
        "authorization",
        "identity",
        "permissions",
        "server"
      ]
    },
    {
      "id": "backend_developer_3",
      "question": "How do database indexes speed up queries and what is the trade-off?",
      "reference": "Indexes speed selective lookups by creating searchable structures but use storage and impose overhead on inserts, updates and deletes.",
      "concepts": [
        "indexes",
        "lookup",
        "storage",
        "inserts",
        "updates"
      ]
    },
    {
      "id": "backend_developer_4",
      "question": "Why use a database transaction for transferring funds between accounts?",
      "reference": "Both account balance updates must be atomic. A transaction commits both changes or rolls back on failure, preserving consistency.",
      "concepts": [
        "atomic",
        "commit",
        "rollback",
        "consistency"
      ]
    },
    {
      "id": "backend_developer_5",
      "question": "How would you handle API rate limiting?",
      "reference": "Apply per-client request quotas using token bucket or sliding window algorithms, return HTTP 429 on excess, and consider a retry-after response.",
      "concepts": [
        "quota",
        "token bucket",
        "sliding window",
        "429",
        "retry"
      ]
    },
    {
      "id": "backend_developer_6",
      "question": "What is database connection pooling and why use it?",
      "reference": "A pool keeps reusable database connections instead of repeatedly establishing new ones. It can reduce connection overhead, but pool size and timeouts must be controlled to avoid exhausting database capacity.",
      "concepts": [
        "pool",
        "reuse",
        "overhead",
        "timeouts",
        "capacity"
      ]
    },
    {
      "id": "backend_developer_7",
      "question": "How would you make an API request idempotent?",
      "reference": "An idempotent operation has the same intended effect when repeated. Use PUT for replacement, unique request identifiers or idempotency keys for retryable creation, and database constraints to prevent duplicate writes.",
      "concepts": [
        "idempotent",
        "PUT",
        "key",
        "retry",
        "duplicate"
      ]
    },
    {
      "id": "backend_developer_8",
      "question": "How do caching and cache invalidation work in a web backend?",
      "reference": "Caching stores frequently accessed results in memory or distributed storage to reduce latency. Cached entries need expiration, versioning or explicit invalidation when source data changes.",
      "concepts": [
        "cache",
        "latency",
        "expiration",
        "invalidation",
        "data"
      ]
    }
  ],
  "Data Analyst": [
    {
      "id": "data_analyst_1",
      "question": "How do you handle missing values without leaking information from test data?",
      "reference": "Inspect missingness, select deletion or imputation based on data, fit median mean or mode imputation on training data only, and apply it to held-out data.",
      "concepts": [
        "missingness",
        "imputation",
        "median",
        "training",
        "leakage"
      ]
    },
    {
      "id": "data_analyst_2",
      "question": "Compare INNER JOIN and LEFT JOIN in SQL.",
      "reference": "INNER JOIN returns only matched rows. LEFT JOIN retains all rows from the left table and fills unmatched columns from the right table with NULL.",
      "concepts": [
        "INNER JOIN",
        "LEFT JOIN",
        "matching",
        "NULL"
      ]
    },
    {
      "id": "data_analyst_3",
      "question": "What would you check before trusting a business dashboard metric?",
      "reference": "Verify the metric definition, source freshness, filters, aggregation grain, nulls and duplicates; reconcile totals with the source.",
      "concepts": [
        "definition",
        "freshness",
        "filters",
        "duplicates",
        "aggregation"
      ]
    },
    {
      "id": "data_analyst_4",
      "question": "Explain why correlation alone does not prove causation.",
      "reference": "Variables may correlate due to confounding factors, reverse causality or coincidence. Controlled experiments or careful causal designs are needed to support causal claims.",
      "concepts": [
        "correlation",
        "causation",
        "confounding",
        "experiment"
      ]
    },
    {
      "id": "data_analyst_5",
      "question": "When would you use the median instead of the mean?",
      "reference": "For skewed distributions or outliers, the median describes central tendency more robustly than the mean. Check the data distribution first.",
      "concepts": [
        "skewed",
        "outliers",
        "median",
        "mean"
      ]
    },
    {
      "id": "data_analyst_6",
      "question": "What does a p-value mean in a hypothesis test?",
      "reference": "A p-value is the probability, under the null hypothesis and the model assumptions, of results at least as extreme as the observed result. It is not the probability the null hypothesis is true.",
      "concepts": [
        "null hypothesis",
        "probability",
        "extreme",
        "assumptions"
      ]
    },
    {
      "id": "data_analyst_7",
      "question": "How do window functions differ from GROUP BY in SQL?",
      "reference": "GROUP BY collapses rows into aggregate groups. Window functions compute results across related rows while preserving individual rows, using OVER with PARTITION BY and optional ORDER BY.",
      "concepts": [
        "GROUP BY",
        "window",
        "OVER",
        "PARTITION BY",
        "rows"
      ]
    },
    {
      "id": "data_analyst_8",
      "question": "How would you investigate a KPI that suddenly doubled overnight?",
      "reference": "Check tracking instrumentation and definition changes, join duplication, filters, time zones and source row counts. Compare affected segments and validate against raw records.",
      "concepts": [
        "instrumentation",
        "duplicates",
        "filters",
        "time zones",
        "raw"
      ]
    }
  ],
  "ML Engineer": [
    {
      "id": "ml_engineer_1",
      "question": "What is overfitting and how do you reduce it?",
      "reference": "Overfitting means learning training noise and generalizing poorly. Use cross-validation, regularization, simpler models and early stopping, then evaluate on held-out data.",
      "concepts": [
        "overfitting",
        "noise",
        "cross-validation",
        "regularization",
        "early stopping"
      ]
    },
    {
      "id": "ml_engineer_2",
      "question": "Compare precision and recall.",
      "reference": "Precision measures true positives divided by predicted positives. Recall measures true positives divided by actual positives. Choose based on false positive and false negative costs.",
      "concepts": [
        "precision",
        "recall",
        "true positives",
        "false positives",
        "false negatives"
      ]
    },
    {
      "id": "ml_engineer_3",
      "question": "Why should preprocessing be fitted only on training data?",
      "reference": "Fitting imputers or scalers on all data leaks information from evaluation into training and inflates performance. Fit on training folds and transform validation or test data.",
      "concepts": [
        "leakage",
        "training",
        "validation",
        "scaler",
        "test"
      ]
    },
    {
      "id": "ml_engineer_4",
      "question": "What is the difference between model drift and data drift?",
      "reference": "Data drift is change in input feature distributions. Concept drift is change in the relationship between features and target. Monitor distributions and prediction quality.",
      "concepts": [
        "distribution",
        "concept drift",
        "features",
        "target",
        "monitor"
      ]
    },
    {
      "id": "ml_engineer_5",
      "question": "How would you evaluate a model for an imbalanced classification dataset?",
      "reference": "Accuracy can hide minority-class errors. Inspect confusion matrix, precision, recall, F1 and precision-recall curves, choosing thresholds for business costs.",
      "concepts": [
        "imbalanced",
        "confusion matrix",
        "precision",
        "recall",
        "F1"
      ]
    },
    {
      "id": "ml_engineer_6",
      "question": "How do gradient descent and learning rate affect model training?",
      "reference": "Gradient descent updates parameters opposite the gradient of loss. Learning rate sets step size; too large can diverge and too small can train slowly. Monitor convergence.",
      "concepts": [
        "gradient",
        "loss",
        "learning rate",
        "diverge",
        "convergence"
      ]
    },
    {
      "id": "ml_engineer_7",
      "question": "Compare bagging and boosting ensembles.",
      "reference": "Bagging fits multiple models, often in parallel on resampled data, reducing variance. Boosting builds models sequentially to correct prior errors and often reduces bias.",
      "concepts": [
        "bagging",
        "boosting",
        "parallel",
        "sequential",
        "variance"
      ]
    },
    {
      "id": "ml_engineer_8",
      "question": "How would you deploy and monitor a classification model?",
      "reference": "Package preprocessing and model inference behind an API, version artifacts, monitor latency, input drift and prediction quality, and plan rollback for regressions.",
      "concepts": [
        "API",
        "version",
        "latency",
        "drift",
        "rollback"
      ]
    }
  ],
  "Data Engineer": [
    {
      "id": "data_engineer_1",
      "question": "Explain ETL versus ELT and when each is useful.",
      "reference": "ETL transforms data before loading into the target system; ELT loads raw data before transformations, often inside a data warehouse. Choose based on platform capabilities and governance.",
      "concepts": [
        "ETL",
        "ELT",
        "transform",
        "load",
        "warehouse"
      ]
    },
    {
      "id": "data_engineer_2",
      "question": "What makes a data ingestion pipeline idempotent?",
      "reference": "An idempotent pipeline can rerun the same batch without duplicate effects. Use unique keys, upserts, checkpoints or deduplication and careful retries.",
      "concepts": [
        "idempotent",
        "duplicate",
        "upsert",
        "checkpoint",
        "retry"
      ]
    },
    {
      "id": "data_engineer_3",
      "question": "How do partitioning and indexing differ in large analytics tables?",
      "reference": "Partitioning divides table data into segments often by date to prune scans. Indexing provides lookup structures for selected columns and has write overhead.",
      "concepts": [
        "partitioning",
        "date",
        "prune",
        "indexing",
        "lookup"
      ]
    },
    {
      "id": "data_engineer_4",
      "question": "How would you detect failed or delayed pipeline runs?",
      "reference": "Monitor pipeline job status, freshness lag, row counts and data quality; emit alerts, use retries and dead-letter handling for failed records.",
      "concepts": [
        "monitor",
        "freshness",
        "row counts",
        "alerts",
        "retry"
      ]
    },
    {
      "id": "data_engineer_5",
      "question": "How would you process late-arriving event data?",
      "reference": "Use event time and watermarks for streaming, allow a lateness window, then backfill or reconcile late records with idempotent updates.",
      "concepts": [
        "event time",
        "watermark",
        "late",
        "backfill",
        "idempotent"
      ]
    },
    {
      "id": "data_engineer_6",
      "question": "What is the difference between batch and streaming pipelines?",
      "reference": "Batch processing handles bounded datasets at intervals, usually optimizing throughput. Streaming handles continuously arriving events with lower latency, but needs event-time and state management.",
      "concepts": [
        "batch",
        "streaming",
        "latency",
        "throughput",
        "event-time"
      ]
    },
    {
      "id": "data_engineer_7",
      "question": "Why use a star schema in a data warehouse?",
      "reference": "A star schema organizes numerical facts in a fact table and descriptive attributes in dimension tables. It supports understandable analytics queries and consistent measures.",
      "concepts": [
        "fact",
        "dimension",
        "star schema",
        "measures"
      ]
    },
    {
      "id": "data_engineer_8",
      "question": "What is CDC and when would you use it?",
      "reference": "Change data capture observes inserts, updates and deletes in a source database and replicates changes incrementally downstream. It helps keep analytics systems synchronized without full reloads.",
      "concepts": [
        "change data capture",
        "inserts",
        "updates",
        "deletes",
        "incremental"
      ]
    }
  ],
  "QA Engineer": [
    {
      "id": "qa_engineer_1",
      "question": "How do unit, integration and end-to-end tests differ?",
      "reference": "Unit tests isolate small components. Integration tests verify interactions between modules or services. End-to-end tests exercise an entire user workflow.",
      "concepts": [
        "unit",
        "integration",
        "end-to-end",
        "workflow"
      ]
    },
    {
      "id": "qa_engineer_2",
      "question": "What should a useful bug report include?",
      "reference": "Include reproducible steps, expected versus actual outcome, environment, severity, evidence and relevant logs to help developers diagnose the issue.",
      "concepts": [
        "steps",
        "expected",
        "actual",
        "environment",
        "logs"
      ]
    },
    {
      "id": "qa_engineer_3",
      "question": "How would you test a login form?",
      "reference": "Cover valid credentials, invalid password, blank fields, input validation, rate limiting, locked accounts and security or accessibility behavior.",
      "concepts": [
        "valid",
        "invalid",
        "blank",
        "rate limiting",
        "accessibility"
      ]
    },
    {
      "id": "qa_engineer_4",
      "question": "What is regression testing and when is it useful?",
      "reference": "Regression testing checks that existing behavior remains correct after code changes. Automate stable critical workflows and rerun after fixes or releases.",
      "concepts": [
        "regression",
        "changes",
        "automate",
        "release"
      ]
    },
    {
      "id": "qa_engineer_5",
      "question": "What is boundary value analysis?",
      "reference": "Boundary value analysis tests values at, just below and just above input limits because errors frequently occur near range boundaries.",
      "concepts": [
        "boundary",
        "below",
        "above",
        "limits"
      ]
    },
    {
      "id": "qa_engineer_6",
      "question": "What is the difference between severity and priority in bug triage?",
      "reference": "Severity measures technical impact of a defect, while priority reflects urgency of fixing it. A visually minor issue may have high priority before a major release.",
      "concepts": [
        "severity",
        "impact",
        "priority",
        "urgency"
      ]
    },
    {
      "id": "qa_engineer_7",
      "question": "How would you test an API endpoint?",
      "reference": "Verify expected status codes and response schema, valid and invalid inputs, authorization, boundary values, error handling and idempotency where applicable.",
      "concepts": [
        "status codes",
        "schema",
        "invalid",
        "authorization",
        "boundary"
      ]
    },
    {
      "id": "qa_engineer_8",
      "question": "What makes a test flaky, and how would you investigate it?",
      "reference": "A flaky test passes and fails without relevant code changes, often due to timing, shared state, nondeterminism or external dependencies. Isolate state and replace unreliable waits with explicit conditions.",
      "concepts": [
        "flaky",
        "timing",
        "shared state",
        "nondeterminism",
        "waits"
      ]
    }
  ],
  "DevOps / Cloud Engineer": [
    {
      "id": "devops_cloud_engineer_1",
      "question": "Describe a typical CI/CD pipeline.",
      "reference": "Continuous integration runs automated builds, static checks and tests on code changes. Continuous delivery or deployment packages and releases validated artifacts with monitoring or rollback.",
      "concepts": [
        "CI",
        "CD",
        "tests",
        "deployment",
        "rollback"
      ]
    },
    {
      "id": "devops_cloud_engineer_2",
      "question": "Why use containers for deployment?",
      "reference": "Containers package an application with its dependencies to improve environment consistency and portability. Images are immutable templates; containers are runtime instances.",
      "concepts": [
        "dependencies",
        "portability",
        "image",
        "container"
      ]
    },
    {
      "id": "devops_cloud_engineer_3",
      "question": "What is the difference between horizontal and vertical scaling?",
      "reference": "Horizontal scaling adds more instances; vertical scaling increases CPU or memory for an instance. Load balancing distributes traffic across instances.",
      "concepts": [
        "horizontal",
        "vertical",
        "instances",
        "CPU",
        "load balancing"
      ]
    },
    {
      "id": "devops_cloud_engineer_4",
      "question": "How should production secrets be managed?",
      "reference": "Use a secrets manager or protected environment variables, apply least privilege, rotate credentials and avoid committing secrets to source control.",
      "concepts": [
        "secrets manager",
        "environment",
        "least privilege",
        "rotate",
        "source control"
      ]
    },
    {
      "id": "devops_cloud_engineer_5",
      "question": "How would you investigate a sudden increase in API latency?",
      "reference": "Check metrics, traces and logs; compare traffic, error rates, dependencies and recent deployments, then isolate the bottleneck and remediate.",
      "concepts": [
        "metrics",
        "traces",
        "logs",
        "traffic",
        "deployment"
      ]
    },
    {
      "id": "devops_cloud_engineer_6",
      "question": "What is infrastructure as code and why is it useful?",
      "reference": "Infrastructure as code declares cloud resources in version-controlled configuration, enabling reproducible provisioning, review and automated updates.",
      "concepts": [
        "infrastructure as code",
        "version",
        "reproducible",
        "configuration",
        "provisioning"
      ]
    },
    {
      "id": "devops_cloud_engineer_7",
      "question": "How do liveness and readiness probes differ in Kubernetes?",
      "reference": "A liveness probe determines when a container should restart. A readiness probe controls whether a pod is eligible to receive traffic. They address different health conditions.",
      "concepts": [
        "liveness",
        "readiness",
        "restart",
        "traffic",
        "pod"
      ]
    },
    {
      "id": "devops_cloud_engineer_8",
      "question": "Why design a deployment rollback strategy?",
      "reference": "Rollback restores a known stable release if a deployment causes errors or latency regressions. Use versioned artifacts, monitoring, and reversible database migrations.",
      "concepts": [
        "rollback",
        "versioned",
        "monitoring",
        "database",
        "stable"
      ]
    }
  ],
  "Cybersecurity Analyst": [
    {
      "id": "cybersecurity_analyst_1",
      "question": "What is the principle of least privilege?",
      "reference": "Grant users and services only the permissions needed to perform their tasks, periodically review access and revoke unnecessary privileges.",
      "concepts": [
        "permissions",
        "needed",
        "review",
        "revoke"
      ]
    },
    {
      "id": "cybersecurity_analyst_2",
      "question": "How does multi-factor authentication reduce account compromise?",
      "reference": "MFA combines independent factors such as knowledge and possession, making a stolen password alone insufficient for authentication.",
      "concepts": [
        "factors",
        "password",
        "possession",
        "authentication"
      ]
    },
    {
      "id": "cybersecurity_analyst_3",
      "question": "What is the difference between hashing and encryption?",
      "reference": "Hashing is a one-way digest used for integrity or password verification with salt and suitable algorithms. Encryption is reversible with a key for confidentiality.",
      "concepts": [
        "hashing",
        "one-way",
        "encryption",
        "key",
        "salt"
      ]
    },
    {
      "id": "cybersecurity_analyst_4",
      "question": "What steps would you take after detecting a suspicious login?",
      "reference": "Validate the alert, inspect identity logs, contain the account or session, reset credentials when warranted, investigate scope and document response.",
      "concepts": [
        "validate",
        "logs",
        "contain",
        "credentials",
        "investigate"
      ]
    },
    {
      "id": "cybersecurity_analyst_5",
      "question": "What is SQL injection and how do parameterized queries help?",
      "reference": "SQL injection occurs when attacker-controlled input is interpreted as SQL syntax. Parameterized queries separate query structure from values, preventing input from changing command logic.",
      "concepts": [
        "input",
        "SQL",
        "parameterized",
        "values",
        "syntax"
      ]
    },
    {
      "id": "cybersecurity_analyst_6",
      "question": "Explain the difference between a vulnerability, threat and risk.",
      "reference": "A vulnerability is a weakness, a threat is a potential cause of harm that might exploit it, and risk combines likelihood and impact of adverse outcomes.",
      "concepts": [
        "vulnerability",
        "threat",
        "risk",
        "likelihood",
        "impact"
      ]
    },
    {
      "id": "cybersecurity_analyst_7",
      "question": "Why are prepared statements important for secure databases?",
      "reference": "Prepared or parameterized queries bind user input as data rather than executable SQL syntax, mitigating SQL injection. They should accompany least-privilege database permissions.",
      "concepts": [
        "parameterized",
        "input",
        "data",
        "SQL injection",
        "permissions"
      ]
    },
    {
      "id": "cybersecurity_analyst_8",
      "question": "What is defense in depth?",
      "reference": "Defense in depth uses multiple complementary security controls across identity, endpoint, network, application and monitoring so one failed control does not fully expose a system.",
      "concepts": [
        "layers",
        "identity",
        "network",
        "application",
        "monitoring"
      ]
    }
  ],
  "Product / Business Analyst": [
    {
      "id": "product_business_analyst_1",
      "question": "How would you define success for a new onboarding flow?",
      "reference": "Identify the target user journey, choose measurable activation and completion metrics, set a baseline and segment results by acquisition channel or cohort.",
      "concepts": [
        "activation",
        "completion",
        "baseline",
        "cohort"
      ]
    },
    {
      "id": "product_business_analyst_2",
      "question": "What is an A/B test and why is randomization important?",
      "reference": "An A/B test randomly assigns users to control and treatment variants, helping reduce selection bias and estimate the effect of a change.",
      "concepts": [
        "control",
        "treatment",
        "random",
        "bias"
      ]
    },
    {
      "id": "product_business_analyst_3",
      "question": "How do you prioritize conflicting stakeholder requirements?",
      "reference": "Clarify goals, user impact, effort, constraints and risk; use an agreed scoring framework, document trade-offs and align owners.",
      "concepts": [
        "impact",
        "effort",
        "risk",
        "trade-offs",
        "stakeholders"
      ]
    },
    {
      "id": "product_business_analyst_4",
      "question": "Explain the difference between a metric and a KPI.",
      "reference": "A metric is any quantitative measurement. A KPI is a selected metric tied directly to an important objective and used to track progress.",
      "concepts": [
        "metric",
        "KPI",
        "objective",
        "progress"
      ]
    },
    {
      "id": "product_business_analyst_5",
      "question": "How would you investigate a sudden drop in conversion rate?",
      "reference": "Verify data instrumentation, segment by channel and device, review funnel stages and releases, and test plausible causes before recommending changes.",
      "concepts": [
        "instrumentation",
        "segment",
        "funnel",
        "releases",
        "test"
      ]
    },
    {
      "id": "product_business_analyst_6",
      "question": "What is a user story and how are acceptance criteria used?",
      "reference": "A user story describes a user's goal and value. Acceptance criteria give specific testable conditions for when the story is complete and align stakeholders with delivery.",
      "concepts": [
        "user",
        "goal",
        "acceptance criteria",
        "testable",
        "stakeholders"
      ]
    },
    {
      "id": "product_business_analyst_7",
      "question": "How would you assess product feature adoption after launch?",
      "reference": "Define eligible users, measure activation and sustained usage by cohort, review retention and guardrail metrics, and distinguish feature exposure from meaningful use.",
      "concepts": [
        "activation",
        "cohort",
        "retention",
        "guardrail",
        "usage"
      ]
    },
    {
      "id": "product_business_analyst_8",
      "question": "Explain a north-star metric and a guardrail metric.",
      "reference": "A north-star metric captures core customer value and strategic progress. Guardrail metrics monitor unintended negative effects, such as errors or churn, while optimizing the main objective.",
      "concepts": [
        "north-star",
        "value",
        "guardrail",
        "negative",
        "churn"
      ]
    }
  ]
}
