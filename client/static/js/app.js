const API = document.body.dataset.api.replace(/\/$/, "");
const PAGE = document.body.dataset.page;
const ID = document.body.dataset.id;

function notify(message, type = "success") {
    const box = document.getElementById("notification");

    box.textContent = message;
    box.className = type;
    box.hidden = false;
}

async function api(path, method = "GET", data = null) {
    const options = {
        method: method,
        headers: {
            "Accept": "application/json"
        }
    };

    if (data !== null) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(data);
    }

    let response;

    try {
        response = await fetch(API + path, options);
    } catch (error) {
        throw new Error(
            "Cannot connect to the backend. Check whether the API server is running."
        );
    }

    const text = await response.text();
    let result = null;

    if (text) {
        try {
            result = JSON.parse(text);
        } catch (error) {
            throw new Error("Unexpected response from the server.");
        }
    }

    if (!response.ok) {
        const error = new Error(
            result?.detail || "Request failed. Please check the entered details."
        );

        error.fields = result;
        throw error;
    }

    return result;
}

function createCell(row, value) {
    const cell = document.createElement("td");
    cell.textContent = value ?? "-";
    row.appendChild(cell);
    return cell;
}

function createBadge(row, status) {
    const cell = document.createElement("td");
    const badge = document.createElement("span");

    badge.className = "badge " + status.toLowerCase();
    badge.textContent = status;

    cell.appendChild(badge);
    row.appendChild(cell);
}

function tableMessage(body, message, columns) {
    body.replaceChildren();

    const row = document.createElement("tr");
    const cell = createCell(row, message);

    cell.colSpan = columns;
    body.appendChild(row);
}

function actionLink(label, href) {
    const link = document.createElement("a");

    link.textContent = label;
    link.href = href;
    link.className = "btn";

    return link;
}

function createActions(row, id) {
    const cell = document.createElement("td");
    const actions = document.createElement("div");

    actions.className = "actions";

    actions.appendChild(
        actionLink("View", `/${PAGE}/${id}/`)
    );

    actions.appendChild(
        actionLink("Edit", `/${PAGE}/${id}/edit/`)
    );

    const button = document.createElement("button");

    button.textContent = "Delete";
    button.className = "danger";

    button.addEventListener("click", async function () {
        if (!confirm("Are you sure you want to delete this record?")) {
            return;
        }

        button.disabled = true;

        try {
            await api(`/${PAGE}/${id}/`, "DELETE");
            await loadRecords();
            notify("Record deleted successfully.");
        } catch (error) {
            notify(error.message, "error");
        } finally {
            button.disabled = false;
        }
    });

    actions.appendChild(button);
    cell.appendChild(actions);
    row.appendChild(cell);
}

async function loadDashboard() {
    const data = await api("/dashboard/summary/");

    const fields = [
        "total_departments",
        "total_students",
        "active_students",
        "inactive_students",
        "graduated_students"
    ];

    for (const field of fields) {
        document.getElementById(field).textContent = data[field];
    }

    const body = document.getElementById("department-counts");
    body.replaceChildren();

    if (!data.department_wise_students.length) {
        tableMessage(body, "No departments available.", 3);
        return;
    }

    for (const department of data.department_wise_students) {
        const row = document.createElement("tr");

        createCell(row, department.department_code);
        createCell(row, department.department_name);
        createCell(row, department.student_count);

        body.appendChild(row);
    }
}

async function loadDepartments(activeOnly = false, currentId = null) {
    const select = document.getElementById("department");

    if (!select) {
        return;
    }

    const path = activeOnly
        ? "/departments/?is_active=true"
        : "/departments/";

    const departments = await api(path);

    for (const department of departments) {
        const option = document.createElement("option");

        option.value = department.id;
        option.textContent = department.department_name;

        if (!department.is_active) {
            option.textContent += " (Inactive)";
        }

        select.appendChild(option);
    }

    if (
        currentId !== null &&
        !departments.some(department => department.id === currentId)
    ) {
        const current = await api(`/departments/${currentId}/`);
        const option = document.createElement("option");

        option.value = current.id;
        option.textContent =
            current.department_name + " (Current - Inactive)";

        select.appendChild(option);
    }
}

async function loadRecords() {
    const body = document.getElementById("records");
    const columns = PAGE === "departments" ? 8 : 10;

    tableMessage(body, "Loading...", columns);

    const params = new URLSearchParams();

    for (const name of ["search", "department", "status", "is_active"]) {
        const field = document.getElementById(name);

        if (field && field.value.trim()) {
            params.set(name, field.value.trim());
        }
    }

    try {
        const records = await api(`/${PAGE}/?${params.toString()}`);

        body.replaceChildren();

        if (!records.length) {
            tableMessage(body, "No records found.", columns);
            return;
        }

        for (const record of records) {
            const row = document.createElement("tr");

            if (PAGE === "departments") {
                createCell(row, record.department_code);
                createCell(row, record.department_name);
                createCell(row, record.hod_name);
                createCell(row, record.email);
                createCell(row, record.contact_number);
                createCell(row, record.student_count);

                createBadge(
                    row,
                    record.is_active ? "Active" : "Inactive"
                );
            } else {
                createCell(row, record.roll_number);
                createCell(
                    row,
                    record.first_name + " " + record.last_name
                );
                createCell(row, record.email);
                createCell(row, record.phone_number);
                createCell(row, record.department_name);
                createCell(row, record.course_name);
                createCell(row, record.percentage + "%");
                createCell(row, record.admission_date);
                createBadge(row, record.student_status);
            }

            createActions(row, record.id);
            body.appendChild(row);
        }
    } catch (error) {
        tableMessage(body, "Unable to load records.", columns);
        notify(error.message, "error");
    }
}

function clearErrors() {
    document.querySelectorAll(".field-error").forEach(
        element => element.remove()
    );

    document.querySelectorAll(".invalid").forEach(
        element => element.classList.remove("invalid")
    );
}

function showFieldErrors(form, errors) {
    if (!errors || typeof errors !== "object") {
        return;
    }

    for (const [name, messages] of Object.entries(errors)) {
        const field = form.elements.namedItem(name);

        if (!field) {
            continue;
        }

        const error = document.createElement("span");

        error.className = "field-error";
        error.textContent = Array.isArray(messages)
            ? messages.join(" ")
            : String(messages);

        field.classList.add("invalid");
        field.after(error);
    }
}

function localDateString(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");

    return `${year}-${month}-${day}`;
}

async function setupForm() {
    const form = document.getElementById("record-form");
    const button = form.querySelector('button[type="submit"]');

    button.disabled = true;

    const today = new Date();

    for (const field of form.querySelectorAll('input[type="date"]')) {
        field.max = localDateString(today);
    }

    if (form.elements.date_of_birth) {
        const cutoff = new Date(today);
        cutoff.setFullYear(cutoff.getFullYear() - 16);

        form.elements.date_of_birth.max = localDateString(cutoff);
    }

    let record = null;

    if (ID) {
        record = await api(`/${PAGE}/${ID}/`);
    }

    if (PAGE === "students") {
        await loadDepartments(
            true,
            record ? record.department : null
        );
    }

    if (record) {
        for (const [name, value] of Object.entries(record)) {
            const field = form.elements.namedItem(name);

            if (!field) {
                continue;
            }

            if (field.type === "checkbox") {
                field.checked = value;
            } else {
                field.value = value ?? "";
            }
        }
    }

    button.disabled = false;

    form.addEventListener("submit", async function (event) {
        event.preventDefault();
        clearErrors();

        const data = Object.fromEntries(new FormData(form));

        for (const key of Object.keys(data)) {
            data[key] = data[key].trim();
        }

        if (PAGE === "departments") {
            data.is_active = form.elements.is_active.checked;
        }

        if (PAGE === "students") {
            data.department = Number(data.department);
        }

        button.disabled = true;

        try {
            const path = ID ? `/${PAGE}/${ID}/` : `/${PAGE}/`;
            const method = ID ? "PUT" : "POST";

            await api(path, method, data);

            sessionStorage.setItem(
                "message",
                "Record saved successfully."
            );

            window.location.href = `/${PAGE}/`;
        } catch (error) {
            showFieldErrors(form, error.fields);
            notify(error.message, "error");
        } finally {
            button.disabled = false;
        }
    });
}

async function loadDetail() {
    const record = await api(`/${PAGE}/${ID}/`);
    const container = document.getElementById("record-detail");

    container.replaceChildren();
    container.className = "detail-grid";

    for (const [key, value] of Object.entries(record)) {
        if (key === "id" || key === "department") {
            continue;
        }

        const item = document.createElement("div");
        const label = document.createElement("strong");
        const content = document.createElement("span");

        item.className = "detail-item";

        label.textContent = key.replace(/_/g, " ").toUpperCase();

        content.textContent = typeof value === "boolean"
            ? (value ? "Yes" : "No")
            : (value ?? "-");

        item.append(label, content);
        container.appendChild(item);
    }

    if (PAGE === "students") {
        const actions = container.parentElement.querySelector(".actions");
        const button = document.createElement("button");

        button.textContent = "Update Status";

        const select = document.createElement("select");
        select.setAttribute("aria-label", "Student status");

        for (const status of ["Active", "Inactive", "Graduated"]) {
            const option = document.createElement("option");
            option.value = status;
            option.textContent = status;
            select.appendChild(option);
        }

        select.value = record.student_status;

        actions.append(select, button);

        button.addEventListener("click", async function () {
            button.disabled = true;

            try {
                await api(`/students/${ID}/`, "PATCH", {
                    student_status: select.value
                });

                sessionStorage.setItem(
                    "message", "Student status updated successfully."
                );

                window.location.reload();
            } catch (error) {
                notify(error.message, "error");
            } finally {
                button.disabled = false;
            }
        });
    }

    if (PAGE === "departments") {
        const students = await api(`/departments/${ID}/students/`);
        const body = document.getElementById("associated-students");

        if (!students.length) {
            tableMessage(body, "No associated students.", 4);
            return;
        }

        for (const student of students) {
            const row = document.createElement("tr");

            createCell(row, student.roll_number);
            createCell(
                row,
                student.first_name + " " + student.last_name
            );
            createCell(row, student.course_name);
            createBadge(row, student.student_status);

            body.appendChild(row);
        }
    }
}

async function initialize() {
    const message = sessionStorage.getItem("message");

    if (message) {
        notify(message);
        sessionStorage.removeItem("message");
    }

    try {
        if (document.getElementById("dashboard")) {
            await loadDashboard();
        }

        if (document.getElementById("records")) {
            const filters = document.getElementById("filters");

            if (PAGE === "students") {
                await loadDepartments();
            }

            filters.addEventListener("submit", function (event) {
                event.preventDefault();
                loadRecords();
            });

            filters.addEventListener("reset", function () {
                setTimeout(loadRecords, 0);
            });

            await loadRecords();
        }

        if (document.getElementById("record-form")) {
            await setupForm();
        }

        if (document.getElementById("record-detail")) {
            await loadDetail();
        }
    } catch (error) {
        notify(error.message, "error");

        const detail = document.getElementById("record-detail");

        if (detail) {
            detail.textContent = "Unable to load record.";
        }
    }
}

document.addEventListener("DOMContentLoaded", initialize);