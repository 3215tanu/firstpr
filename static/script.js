
// ======================================
// LOAD GITHUB ISSUES
// ======================================

async function loadIssues() {

    const container = document.getElementById("issues-container");

    const skillFilter = document.getElementById("skill-filter");
    const sortFilter = document.getElementById("sort-filter");

    // Show loading message
    container.innerHTML = "<p>Loading issues...</p>";

    try {

        const skillLevel = skillFilter.value;
        const sortBy = sortFilter.value;

        const params = new URLSearchParams({
            skill_level: skillLevel,
            sort_by: sortBy
        });

        const response = await fetch(`/issues?${params}`);

        if (!response.ok) {
            throw new Error("Unable to fetch issues");
        }

        const data = await response.json();

        // Validate API response
        if (!Array.isArray(data.issues)) {
            throw new Error("Invalid API response");
        }

        // Clear old content
        container.innerHTML = "";

        // Total issue count
        const issueCount = document.createElement("h3");
        issueCount.id = "issue-count";
        issueCount.textContent =
            `${data.issues.length} Issues Found`;

        container.appendChild(issueCount);

        // Handle empty results
        if (data.issues.length === 0) {

            const message = document.createElement("p");
            message.id = "no-results";
            message.textContent = "No issues found.";

            container.appendChild(message);
            return;
        }

        // Create issue cards
        data.issues.forEach(issue => {

            const card = document.createElement("div");
            card.className = "issue-card";

            card.dataset.language =
                (issue.language || "Unknown").trim();

            // Issue title
            const title = document.createElement("h3");
            title.textContent = issue.title || "Untitled Issue";

            // Repository
            const repository = document.createElement("p");

            const repositoryName = (issue.repository_url || "")
                .replace("https://api.github.com/repos/", "");

            repository.textContent =
                "Repository: " + (repositoryName || "Unknown");

            // Programming language
            const language = document.createElement("p");
            language.textContent =
                "Language: " + (issue.language || "Unknown");

            // Score
            const scoreValue = Number(issue.beginner_score) || 0;

            const score = document.createElement("p");
            score.className = "issue-score";
            score.textContent = "Score: " + scoreValue + "/100";

            // Match badge
            const badge = document.createElement("p");

            if (scoreValue >= 80) {

                badge.textContent = "Great First Pick";
                badge.className = "match-badge great";

            } else if (scoreValue >= 60) {

                badge.textContent = "Good Match";
                badge.className = "match-badge good";

            } else if (scoreValue >= 40) {

                badge.textContent = "Worth a Look";
                badge.className = "match-badge average";

            } else {

                badge.textContent = "Challenging";
                badge.className = "match-badge challenging";
            }

            // Labels
            const labels = document.createElement("p");

            const labelNames = Array.isArray(issue.labels)
                ? issue.labels.map(label => label.name || "")
                : [];

            labels.textContent =
                "Labels: " + (labelNames.filter(Boolean).join(", ") || "No labels");

            // Comments
            const comments = document.createElement("p");

            comments.textContent =
                "Comments: " + (issue.comments ?? 0);

            // Repository stars
            const stars = document.createElement("p");

            stars.textContent =
                "Repository Stars: " +
                (issue.repository_stars ?? "Unknown");

            // Issue age
            const age = document.createElement("p");

            const createdDate = new Date(issue.created_at);
            const currentDate = new Date();

            if (!isNaN(createdDate.getTime())) {

                const daysOld = Math.max(
                    0,
                    Math.floor(
                        (currentDate - createdDate) /
                        (1000 * 60 * 60 * 24)
                    )
                );

                age.textContent = "Issue Age: " + daysOld + " days ago";

            } else {

                age.textContent = "Issue Age: Unknown";
            }

            // Issue link
            const link = document.createElement("a");

            link.textContent = "View Issue";
            link.href = issue.html_url || "#";
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            // Add elements to card
            card.appendChild(title);
            card.appendChild(repository);
            card.appendChild(language);
            card.appendChild(score);
            card.appendChild(badge);
            card.appendChild(labels);
            card.appendChild(comments);
            card.appendChild(stars);
            card.appendChild(age);
            card.appendChild(link);

            container.appendChild(card);
        });

        // Apply search and language filters
        applyFilters();

    } catch (error) {

        container.innerHTML = "";

        const errorMessage = document.createElement("p");

        errorMessage.textContent =
            "Error loading issues. Please try again later.";

        container.appendChild(errorMessage);

        console.error("Issue loading error:", error);
    }
}


// ======================================
// SEARCH AND LANGUAGE FILTERING
// ======================================

function applyFilters() {

    const container = document.getElementById("issues-container");

    const searchInput = document.getElementById("search-input");
    const languageFilter = document.getElementById("language-filter");

    const searchText = searchInput.value.toLowerCase().trim();

    const selectedLanguage = languageFilter.value
        .trim()
        .toLowerCase();

    const issueCards = container.querySelectorAll(".issue-card");

    // Filter issue cards
    issueCards.forEach(card => {

        const issueText = card.textContent.toLowerCase();

        const cardLanguage = (card.dataset.language || "unknown")
            .trim()
            .toLowerCase();

        const matchesSearch =
            issueText.includes(searchText);

        const matchesLanguage =
            selectedLanguage === "all" ||
            cardLanguage === selectedLanguage;

        card.style.display =
            matchesSearch && matchesLanguage ? "block" : "none";
    });

    // Count visible issues
    const visibleCount = [...issueCards].filter(
        card => card.style.display !== "none"
    ).length;

    // Update issue count
    const issueCount = document.getElementById("issue-count");

    if (issueCount) {

        issueCount.textContent =
            `${visibleCount} Matching Issues`;
    }

    // Handle no results
    let noResults = document.getElementById("no-results");

    if (!noResults) {

        noResults = document.createElement("p");
        noResults.id = "no-results";

        container.appendChild(noResults);
    }

    noResults.textContent =
        "No matching issues found.";

    noResults.style.display =
        visibleCount === 0 ? "block" : "none";
}


// ======================================
// EVENT LISTENERS
// ======================================

function initializeApp() {

    document.getElementById("search-input")
        .addEventListener("input", applyFilters);

    document.getElementById("language-filter")
        .addEventListener("change", applyFilters);

    document.getElementById("skill-filter")
        .addEventListener("change", loadIssues);

    document.getElementById("sort-filter")
        .addEventListener("change", loadIssues);

    // Load issues when page opens
    loadIssues();
}


// Wait until HTML is loaded
if (document.readyState === "loading") {

    document.addEventListener("DOMContentLoaded", initializeApp);

} else {

    initializeApp();
}
