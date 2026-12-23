
const province = document.getElementById("province");
const district = document.getElementById("district");
const ds = document.getElementById("ds");
const gn = document.getElementById("gn");
const result = document.getElementById("result");

// Fetch locations from Flask API
async function loadLocations(level, parentId = null) {

    let url = `/api/locations?level=${level}`;

    if (parentId) {
        url += `&parent_id=${encodeURIComponent(parentId)}`;
    }

    const response = await fetch(url);

    if (!response.ok) {
        throw new Error("Failed to load locations");
    }

    return await response.json();
}

// Add locations to a dropdown
function populateDropdown(select, locations, placeholder) {

    select.innerHTML = `<option value="">${placeholder}</option>`;

    locations.forEach(location => {

        const option = document.createElement("option");

        option.value = location.id;

        const english = location.name_en || "";
        const local = location.name_local || "";

        option.textContent = local
            ? `${english} (${local})`
            : english || location.id;

        select.appendChild(option);
    });

    select.disabled = false;
}

// Reset a dropdown
function resetDropdown(select, placeholder) {
    select.innerHTML = `<option value="">${placeholder}</option>`;
    select.disabled = true;
}

// Load provinces when page opens
async function initialize() {
    try {
        const locations = await loadLocations(1);
        populateDropdown(province, locations, "Select province");
    } catch (error) {
        result.textContent = error.message;
    }
}

// Province selection
province.addEventListener("change", async () => {

    resetDropdown(district, "Select district");
    resetDropdown(ds, "Select DS Division");
    resetDropdown(gn, "Select GN Division");
    result.textContent = "";

    if (!province.value) return;

    try {
        const locations = await loadLocations(2, province.value);
        populateDropdown(district, locations, "Select district");
    } catch (error) {
        result.textContent = error.message;
    }
});

// District selection
district.addEventListener("change", async () => {

    resetDropdown(ds, "Select DS Division");
    resetDropdown(gn, "Select GN Division");
    result.textContent = "";

    if (!district.value) return;

    try {
        const locations = await loadLocations(3, district.value);
        populateDropdown(ds, locations, "Select DS Division");
    } catch (error) {
        result.textContent = error.message;
    }
});

// DS selection
ds.addEventListener("change", async () => {

    resetDropdown(gn, "Select GN Division");
    result.textContent = "";

    if (!ds.value) return;

    try {
        const locations = await loadLocations(4, ds.value);
        populateDropdown(gn, locations, "Select GN Division");
    } catch (error) {
        result.textContent = error.message;
    }
});

// GN selection
gn.addEventListener("change", () => {

    if (!gn.value) {
        result.textContent = "";
        return;
    }

    const selected = gn.options[gn.selectedIndex];

    result.textContent = `Selected GN Division: ${selected.textContent}
    | ID: ${gn.value}`;
});

initialize();
