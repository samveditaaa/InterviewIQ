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
    }
  ]
}
