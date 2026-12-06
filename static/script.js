
async function loadIssues() {

    const container = document.getElementById("issues-container");

    const skillFilter = document.getElementById("skill-filter");
    const sortFilter = document.getElementById("sort-filter");

    try {
        const skillLevel = skillFilter.value;
        const sortBy = sortFilter.value;

        const response = await fetch(
            `/issues?skill_level=${skillLevel}&sort_by=${sortBy}`
        );

        if (!response.ok) {
            throw new Error("Unable to fetch issues");
        }

        const data = await response.json();

        // Clear old content first
        container.innerHTML = "";

        // Total issue count
        const issueCount = document.createElement("h3");
        issueCount.id = "issue-count";
        issueCount.textContent =
            `${data.issues.length} Issues Found`;

        container.appendChild(issueCount);

        if (data.issues.length === 0) {
            container.appendChild(document.createTextNode(
                "No issues found."
            ));
            return;
        }

        data.issues.forEach(issue => {

            const card = document.createElement("div");
            card.className = "issue-card";
            card.dataset.language = issue.language || "Unknown";

            // Issue title
            const title = document.createElement("h3");
            title.textContent = issue.title;

            // Repository
            const repository = document.createElement("p");
            repository.textContent =
                "Repository: " +
                issue.repository_url.split("/").slice(-2).join("/");

            // Programming language
            const language = document.createElement("p");
            language.textContent =
                "Language: " + (issue.language || "Unknown");

            // Score
            const score = document.createElement("p");
            score.className = "issue-score";
            score.textContent =
                "Score: " + issue.beginner_score + "/100";

            // Match badge
            const badge = document.createElement("p");
            const issueScore = issue.beginner_score;

            if (issueScore >= 80) {
                badge.textContent = "Great First Pick";
                badge.className = "match-badge great";
            } else if (issueScore >= 60) {
                badge.textContent = "Good Match";
                badge.className = "match-badge good";
            } else if (issueScore >= 40) {
                badge.textContent = "Worth a Look";
                badge.className = "match-badge average";
            } else {
                badge.textContent = "Challenging";
                badge.className = "match-badge challenging";
            }

            // Labels
            const labels = document.createElement("p");

            const labelNames = (issue.labels || []).map(
                label => label.name
            );

            labels.textContent =
                "Labels: " + (labelNames.join(", ") || "No labels");

            // Comments
            const comments = document.createElement("p");
            comments.textContent =
                "Comments: " + (issue.comments ?? 0);

            // Repository stars
            const stars = document.createElement("p");
            stars.textContent =
                "Repository Stars: " + (issue.repository_stars ?? "Unknown");

            // Issue age
            const age = document.createElement("p");

            const createdDate = new Date(issue.created_at);
            const currentDate = new Date();

            const daysOld = Math.max(
                0,
                Math.floor(
                    (currentDate - createdDate) / (1000 * 60 * 60 * 24)
                )
            );

            age.textContent = "Issue Age: " + daysOld + " days ago";

            // Issue link
            const link = document.createElement("a");
            link.textContent = "View Issue";
            link.href = issue.html_url;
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

        applyFilters();

    } catch (error) {
        container.textContent =
            "Error loading issues. Please try again.";

        console.error(error);
    }
}


// Search and Language filtering
function applyFilters() {

    const container = document.getElementById("issues-container");

    const searchInput = document.getElementById("search-input");
    const languageFilter = document.getElementById("language-filter");

    const searchText = searchInput.value.toLowerCase();
    const selectedLanguage = languageFilter.value;

    const issueCards = container.querySelectorAll(".issue-card");

    issueCards.forEach(card => {

        const issueText = card.textContent.toLowerCase();
        const cardLanguage = card.dataset.language;

        const matchesSearch = issueText.includes(searchText);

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

    // No results message
    let noResults = document.getElementById("no-results");

    if (!noResults) {
        noResults = document.createElement("p");
        noResults.id = "no-results";
        container.appendChild(noResults);
    }

    noResults.textContent =
        visibleCount === 0 ? "No matching issues found." : "";

    noResults.style.display =
        visibleCount === 0 ? "block" : "none";
}


// Event listeners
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
