
document.addEventListener("DOMContentLoaded", function () {

    const savedResult = sessionStorage.getItem("routeResult");

    const heading = document.getElementById("routeHeading");
    const cardsContainer = document.getElementById("routeCards");

    if (!savedResult) {
        heading.textContent = "No route results available.";
        cardsContainer.textContent =
            "Please return to Home and calculate a route.";
        return;
    }

    let result;

    try {
        result = JSON.parse(savedResult);
    } catch (error) {
        heading.textContent = "Invalid route information.";
        return;
    }

    if (!result.success || !result.routes || !result.routes.length) {
        heading.textContent = "No suitable routes found.";
        return;
    }

    if (typeof L === "undefined") {
        heading.textContent = "Map library could not be loaded.";
        return;
    }

    // Display source and destination

    heading.textContent =
        result.source + " → " + result.destination;

    document.getElementById("routeDescription").textContent =
        result.total_routes + " real pedestrian route(s) compared.";

    const recommended = result.recommended_route;

    document.getElementById("recommendedTitle").textContent =
        "Route " + recommended.route_id;

    document.getElementById("recommendedDistance").textContent =
        recommended.distance_km + " km";

    document.getElementById("recommendedDuration").textContent =
        recommended.duration_minutes + " minutes";

    document.getElementById("recommendedCost").textContent =
        recommended.total_cost;

    document.getElementById("recommendedProfile").textContent =
        "Accessibility profile: " + result.profile;

    document.getElementById("recommendedExplanation").textContent =
        "This route has the lowest calculated cost among the available candidates.";

    // Initialize map

    const map = L.map("routeMap");

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution: '&copy; OpenStreetMap contributors',
            maxZoom: 19
        }
    ).addTo(map);

    // Convert coordinates from [longitude, latitude]
    // to Leaflet's [latitude, longitude]

    const source = [
        result.source_coordinates[1],
        result.source_coordinates[0]
    ];

    const destination = [
        result.destination_coordinates[1],
        result.destination_coordinates[0]
    ];

    L.marker(source)
        .addTo(map)
        .bindPopup("<b>Starting Location</b><br>" + escapeHTML(result.source));

    L.marker(destination)
        .addTo(map)
        .bindPopup("<b>Destination</b><br>" + escapeHTML(result.destination));

    const colors = [
        "#16a34a",
        "#2563eb",
        "#f59e0b",
        "#9333ea",
        "#0891b2"
    ];

    const routeLayers = [];

    const allLayers = [];
    function renderNavigationInstructions(route) {

    const container = document.getElementById(
        "navigationInstructions"
    );

    const routeName = document.getElementById(
        "navigationRouteName"
    );

    container.replaceChildren();

    routeName.textContent =
        "Directions for Route " + route.route_id;

    const segments = route.segments || [];

    if (!segments.length) {
        container.textContent =
            "No turn-by-turn instructions are available.";
        return;
    }

    let stepNumber = 1;
    let hasSteps = false;

    segments.forEach(function (segment) {

        const steps = segment.steps || [];

        steps.forEach(function (step) {

            hasSteps = true;

            const card = document.createElement("div");
            card.className = "navigation-step";

            const heading = document.createElement("h4");

            heading.textContent =
                stepNumber + ". " +
                (step.instruction || "Continue along the route");

            const road = document.createElement("p");

            road.textContent =
                "Road: " + (step.name || "Unnamed road");

            const distance = document.createElement("p");

            distance.textContent =
                "Distance: " +
                (Number(step.distance || 0) >= 1000
                    ? (Number(step.distance) / 1000).toFixed(2) + " km"
                    : Math.round(Number(step.distance || 0)) + " m");

            const duration = document.createElement("p");

            duration.textContent =
                "Estimated time: " +
                Math.round(Number(step.duration || 0) / 60) +
                " minutes";

            card.appendChild(heading);
            card.appendChild(road);
            card.appendChild(distance);
            card.appendChild(duration);

            container.appendChild(card);

            stepNumber++;

        });

    });

    if (!hasSteps) {
        container.textContent =
            "The routing service did not return individual navigation steps.";
    }
}

    // Create route cards and draw route geometries

    result.routes.forEach(function (route, index) {

        const isRecommended = route.recommended === true;

        const color = isRecommended
            ? "#16a34a"
            : colors[index % colors.length];

        const geometry = route.geometry;

        if (
            !geometry ||
            geometry.type !== "LineString" ||
            !Array.isArray(geometry.coordinates)
        ) {
            console.warn("Invalid geometry for route", route.route_id);
            return;
        }

        const geoJsonLayer = L.geoJSON(geometry, {

            style: {
                color: color,
                weight: isRecommended ? 7 : 5,
                opacity: isRecommended ? 0.95 : 0.7
            }

        }).addTo(map);

        routeLayers.push({
            route: route,
            layer: geoJsonLayer,
            color: color
        });

        allLayers.push(geoJsonLayer);

        // Create route card

        const card = document.createElement("div");

        card.className = "route-card";

        if (isRecommended) {
            card.classList.add("recommended");
            card.classList.add("selected");
        }

        const title = document.createElement("h3");

        title.textContent =
            "Route " + route.route_id +
            (isRecommended ? " — Recommended" : " — Alternative");

        const badge = document.createElement("span");

        badge.className = "route-label";

        badge.textContent = isRecommended
            ? "BEST MATCH"
            : "ALTERNATIVE";

        const distance = document.createElement("p");

        distance.textContent =
            "Distance: " + route.distance_km + " km";

        const duration = document.createElement("p");

        duration.textContent =
            "Estimated time: " + route.duration_minutes + " minutes";

        const cost = document.createElement("p");

        cost.textContent =
            "Accessibility cost: " + route.total_cost;

        const selectButton = document.createElement("button");

        selectButton.type = "button";
        selectButton.className = "primary-button";
        selectButton.textContent = "Show this route";

        card.appendChild(badge);
        card.appendChild(title);
        card.appendChild(distance);
        card.appendChild(duration);
        
        
card.appendChild(cost);

// Accessibility breakdown
const breakdown = document.createElement("div");

breakdown.className = "accessibility-breakdown";

const breakdownTitle = document.createElement("h4");

breakdownTitle.textContent = "Accessibility Analysis";

breakdown.appendChild(breakdownTitle);

const accessibility = route.accessibility_data || {};

const analysisItems = [
    {
        label: "Surface Penalty",
        value: route.surface_penalty
    },
    {
        label: "Steepness Penalty",
        value: route.steepness_penalty
    },
    {
        label: "Suitability Penalty",
        value: route.suitability_penalty
    },
    {
        label: "Average Suitability",
        value: route.average_suitability
    },
    {
        label: "Unknown Surface",
        value: route.unknown_surface_distance + " m"
    }
];

analysisItems.forEach(function (item) {

    const row = document.createElement("div");

    row.className = "accessibility-item";

    const label = document.createElement("span");
    label.textContent = item.label;

    const value = document.createElement("strong");

    value.textContent =
        item.value === null || item.value === undefined
            ? "Not available"
            : item.value;

    row.appendChild(label);
    row.appendChild(value);

    breakdown.appendChild(row);
});

// Show surface information
if (accessibility.surface && accessibility.surface.length) {

    const surfaceTitle = document.createElement("h4");

    surfaceTitle.textContent = "Surface Conditions";

    breakdown.appendChild(surfaceTitle);

    accessibility.surface.forEach(function (surface) {

        const row = document.createElement("p");

        row.textContent =
            surface.name + ": " +
            Number(surface.percentage || 0).toFixed(1) +
            "% of route";

        breakdown.appendChild(row);

    });
}

// Show limitations
if (route.limitations && route.limitations.length) {

    route.limitations.forEach(function (limitation) {

        const warning = document.createElement("div");

        warning.className = "accessibility-warning";

        warning.textContent = limitation;

        breakdown.appendChild(warning);

    });

}

card.appendChild(breakdown);

card.appendChild(selectButton);


        cardsContainer.appendChild(card);

        // Select and highlight route

        function selectRoute() {

            routeLayers.forEach(function (item) {

                item.layer.setStyle({
                    weight: item.route.route_id === route.route_id ? 8 : 4,
                    opacity: item.route.route_id === route.route_id ? 1 : 0.35
                });

                item.layer.bringToFront();

            });

            cardsContainer.querySelectorAll(".route-card")
                .forEach(function (item) {
                    item.classList.remove("selected");
                });

            card.classList.add("selected");

            geoJsonLayer.bringToFront();
            renderNavigationInstructions(route);

            map.fitBounds(geoJsonLayer.getBounds(), {
                padding: [30, 30]
            });

        }

        card.addEventListener("click", selectRoute);

        selectButton.addEventListener("click", function (event) {
            event.stopPropagation();
            selectRoute();
        });

    });

    if (allLayers.length === 0) {
        heading.textContent = "No valid route geometry was received.";
        return;
    }

    // Initially show all routes

    const group = L.featureGroup(allLayers);

    map.fitBounds(group.getBounds(), {
        padding: [30, 30]
    });

    // Highlight recommended route initially

    const recommendedLayer = routeLayers.find(function (item) {
        return item.route.recommended === true;
    });

    if (recommendedLayer) {

        routeLayers.forEach(function (item) {

            if (item !== recommendedLayer) {
                item.layer.setStyle({
                    opacity: 0.55,
                    weight: 4
                });
            }

        });

        recommendedLayer.layer.bringToFront();
        renderNavigationInstructions(recommendedLayer.route);
    }

    // Escape HTML in popup text

    function escapeHTML(value) {

        const element = document.createElement("div");

        element.textContent = value;

        return element.innerHTML;
    }

});

