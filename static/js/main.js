/* -------------------------------------------------------------
 * GCP NextGen Summit 2026 - Main JavaScript
 * Real-time frontend filtering, dynamic UI interactions, and state management
 * ------------------------------------------------------------- */

document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("searchInput");
    const categoryButtons = document.querySelectorAll(".filter-btn");
    const categoryInput = document.getElementById("categoryInput");
    const talkNodes = document.querySelectorAll(".timeline-node.talk-node");
    const breakNodes = document.querySelectorAll(".timeline-node.break-node");
    const timelineContainer = document.getElementById("timelineContainer");
    const searchForm = document.getElementById("searchForm");
    
    // Bookmark State & Elements
    const bookmarkButtons = document.querySelectorAll(".bookmark-btn");
    const navItineraryBtn = document.getElementById("navItineraryBtn");
    const bookmarkCountSpan = document.getElementById("bookmarkCount");
    let bookmarkedTalks = JSON.parse(localStorage.getItem("bookmarkedTalks")) || [];

    // Create an empty state element dynamically if it doesn't exist
    let emptyState = document.querySelector(".empty-state-card");
    if (!emptyState) {
        emptyState = document.createElement("div");
        emptyState.className = "empty-state-card";
        emptyState.style.display = "none";
        emptyState.innerHTML = `
            <div class="empty-icon"><i class="fa-solid fa-circle-exclamation"></i></div>
            <h3>No Sessions Found</h3>
            <p>We couldn't find any talks matching your search criteria. Try removing some filters or check your spelling.</p>
            <button type="button" class="empty-state-btn" id="resetFiltersBtn">Reset Filters</button>
        `;
        timelineContainer.appendChild(emptyState);
        
        // Add event listener to the dynamically created reset button
        document.getElementById("resetFiltersBtn").addEventListener("click", resetFilters);
    } else {
        // If it exists (rendered by backend), hook up the reset button or link
        const resetLink = document.querySelector(".reset-filter-link");
        if (resetLink) {
            resetLink.addEventListener("click", (e) => {
                e.preventDefault();
                resetFilters();
            });
        }
    }

    // Active state tracking
    let currentCategory = categoryInput.value || "all";
    let currentSearchQuery = searchInput.value.trim().toLowerCase();

    // Initialize UI based on initial values & bookmarks
    updateBookmarksUI();
    filterSchedule();

    // Event Listener: Search input keyup/input (Real-time search)
    searchInput.addEventListener("input", (e) => {
        currentSearchQuery = e.target.value.trim().toLowerCase();
        filterSchedule();
    });

    // Event Listener: Category buttons (including "saved")
    categoryButtons.forEach(button => {
        button.addEventListener("click", () => {
            // Remove active class from all buttons
            categoryButtons.forEach(btn => btn.classList.remove("active"));
            
            // Add active class to clicked button
            button.classList.add("active");
            
            // Update active category
            currentCategory = button.getAttribute("data-category");
            categoryInput.value = currentCategory;
            
            filterSchedule();
        });
    });

    // Click listener to toggle bookmarks
    bookmarkButtons.forEach(btn => {
        btn.addEventListener("click", (e) => {
            e.stopPropagation(); // Stop event bubbling to card
            const talkId = parseInt(btn.getAttribute("data-talk-id"));
            const index = bookmarkedTalks.indexOf(talkId);
            
            if (index === -1) {
                bookmarkedTalks.push(talkId);
            } else {
                bookmarkedTalks.splice(index, 1);
            }
            
            localStorage.setItem("bookmarkedTalks", JSON.stringify(bookmarkedTalks));
            updateBookmarksUI();
            
            // If currently filtering by saved itinerary, immediately update layout
            if (currentCategory === "saved") {
                filterSchedule();
            }
        });
    });

    // Clicking Saved indicator in header navigates and filters to itinerary
    if (navItineraryBtn) {
        navItineraryBtn.addEventListener("click", () => {
            const savedFilterBtn = document.getElementById("filter-btn-saved");
            if (savedFilterBtn) {
                savedFilterBtn.click();
                document.querySelector(".filter-section").scrollIntoView({ behavior: "smooth" });
            }
        });
    }

    // Prevent full page reload on form submit if JS is running smoothly,
    // to keep the ultra-responsive instant-filter feel.
    searchForm.addEventListener("submit", (e) => {
        e.preventDefault();
        filterSchedule();
        // Update URL query parameters without page refresh
        const url = new URL(window.location);
        url.searchParams.set("q", searchInput.value);
        url.searchParams.set("category", currentCategory);
        window.history.pushState({}, "", url);
    });

    // Helper: Sync Bookmark UI state
    function updateBookmarksUI() {
        if (bookmarkCountSpan) {
            bookmarkCountSpan.textContent = bookmarkedTalks.length;
        }
        
        bookmarkButtons.forEach(btn => {
            const talkId = parseInt(btn.getAttribute("data-talk-id"));
            const isBookmarked = bookmarkedTalks.includes(talkId);
            const icon = btn.querySelector("i");
            
            if (isBookmarked) {
                btn.classList.add("bookmarked");
                if (icon) icon.className = "fa-solid fa-bookmark";
            } else {
                btn.classList.remove("bookmarked");
                if (icon) icon.className = "fa-regular fa-bookmark";
            }
        });
    }

    // Function to filter schedule talks and breaks
    function filterSchedule() {
        let visibleTalksCount = 0;
        const isFilteringActive = currentSearchQuery !== "" || currentCategory !== "all";

        talkNodes.forEach(node => {
            const talkId = parseInt(node.getAttribute("data-talk-id"));
            const category = node.getAttribute("data-category");
            const title = node.getAttribute("data-title");
            const speakers = node.getAttribute("data-speakers");
            const description = node.getAttribute("data-description");

            // Check if matches category filter (special logic for "saved" itinerary track)
            let matchesCategory = false;
            if (currentCategory === "all") {
                matchesCategory = true;
            } else if (currentCategory === "saved") {
                matchesCategory = bookmarkedTalks.includes(talkId);
            } else {
                matchesCategory = category === currentCategory;
            }
            
            // Check if matches search text (title, speakers, description)
            const matchesSearch = currentSearchQuery === "" || 
                                  title.includes(currentSearchQuery) || 
                                  speakers.includes(currentSearchQuery) || 
                                  description.includes(currentSearchQuery);

            if (matchesCategory && matchesSearch) {
                // Show card with a smooth transition
                node.style.display = "grid";
                setTimeout(() => {
                    node.style.opacity = "1";
                    node.style.transform = "translateY(0)";
                }, 50);
                visibleTalksCount++;
            } else {
                // Hide card
                node.style.opacity = "0";
                node.style.transform = "translateY(15px)";
                node.style.display = "none";
            }
        });

        // Handle breaks (lunch, coffee):
        // Only show break nodes when NO filters/search queries are active.
        // This ensures the timetable doesn't look fragmented when looking for specific talks.
        breakNodes.forEach(node => {
            if (isFilteringActive) {
                node.style.opacity = "0";
                node.style.display = "none";
            } else {
                node.style.display = "grid";
                setTimeout(() => {
                    node.style.opacity = "1";
                }, 50);
            }
        });

        // Toggle Empty State message
        if (visibleTalksCount === 0) {
            emptyState.style.display = "flex";
            setTimeout(() => {
                emptyState.style.opacity = "1";
            }, 50);
        } else {
            emptyState.style.opacity = "0";
            emptyState.style.display = "none";
        }
        
        // Dynamic banner update if filtering status element exists
        const statusAlert = document.querySelector(".filter-status-alert");
        if (statusAlert) {
            if (isFilteringActive) {
                statusAlert.style.display = "flex";
                statusAlert.querySelector("span").textContent = `Showing ${visibleTalksCount} talk${visibleTalksCount !== 1 ? 's' : ''} matching your criteria.`;
            } else {
                statusAlert.style.display = "none";
            }
        } else if (isFilteringActive) {
            // Create status alert if not present
            const alert = document.createElement("div");
            alert.className = "filter-status-alert";
            alert.innerHTML = `
                <span>Showing ${visibleTalksCount} talk${visibleTalksCount !== 1 ? 's' : ''} matching your criteria.</span>
                <a href="#" class="reset-filter-link" id="resetAlertLink">Reset all filters</a>
            `;
            timelineContainer.insertBefore(alert, timelineContainer.firstChild);
            document.getElementById("resetAlertLink").addEventListener("click", (e) => {
                e.preventDefault();
                resetFilters();
            });
        }
    }

    // Reset filters helper
    function resetFilters() {
        searchInput.value = "";
        currentSearchQuery = "";
        currentCategory = "all";
        categoryInput.value = "all";
        
        categoryButtons.forEach(btn => {
            if (btn.getAttribute("data-category") === "all") {
                btn.classList.add("active");
            } else {
                btn.classList.remove("active");
            }
        });

        // Update URL
        const url = new URL(window.location);
        url.searchParams.delete("q");
        url.searchParams.delete("category");
        window.history.pushState({}, "", url);
        
        // Remove filter status alert from DOM if it was created dynamically
        const statusAlert = document.querySelector(".filter-status-alert");
        if (statusAlert) {
            statusAlert.style.display = "none";
        }

        filterSchedule();
    }
});
