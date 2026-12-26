"use strict";
const MAX_IDENTIFIERS = 500;
const MAX_LENGTH = 128;
const PAGE_SIZE = 50;
const $ = (id) => document.getElementById(id);
const input = $("identifiers");
const form = $("check-form");
const validateButton = $("validate-button");
const example = [
  "L17110MH1973PLC019786",
  "U12345KA2020PTC000123",
  "AAA-1234",
  "U12345XX2099ZZZ12345X",
  "AAA1234",
  " aaa-1234 "
].join("\n");
const state = { batch: null, filter: "all", page: 1, pending: false, submittedText: null };

function entries() {
  return input.value.split(/\r\n|\n|\r/).filter((line) => line.trim() !== "");
}
function announce(message) { $("status-message").textContent = message; }
function clearError() {
  $("input-error").hidden = true;
  $("input-error").textContent = "";
  input.removeAttribute("aria-invalid");
}
function showError(message, fieldError = true) {
  $("input-error").textContent = message;
  $("input-error").hidden = false;
  if (fieldError) {
    input.setAttribute("aria-invalid", "true");
    input.focus();
  } else {
    announce(message);
  }
}
function refreshInput() {
  const count = entries().length;
  $("input-count").textContent = count + " / " + MAX_IDENTIFIERS;
  $("input-count").classList.toggle("over-limit", count > MAX_IDENTIFIERS);
  clearError();
  $("previous-results").hidden = !state.batch || state.submittedText === input.value;
}
function loadExample() {
  input.value = example;
  refreshInput();
  input.focus();
}
function clearInput() {
  input.value = "";
  refreshInput();
  input.focus();
}
function setPending(pending) {
  state.pending = pending;
  validateButton.disabled = pending;
  input.readOnly = pending;
  $("load-example").disabled = pending;
  $("clear-input").disabled = pending;
  $("empty-example").disabled = pending;
  validateButton.querySelector(".button-label").textContent = pending ? "Validating…" : "Validate identifiers";
  $("button-icon").classList.toggle("spinner", pending);
  $("button-icon").textContent = pending ? "" : "→";
  form.setAttribute("aria-busy", String(pending));
  if (pending) announce("Validating identifiers.");
}

function node(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = String(text);
  return element;
}
function cell(label, value, secondary, empty) {
  const td = document.createElement("td");
  td.append(node("span", "mobile-label", label));
  const absent = value === null || value === undefined || value === "";
  td.append(node("span", absent ? "field-empty" : "field-main", absent ? empty : value));
  if (!absent && secondary) td.append(node("span", "field-sub", secondary));
  return td;
}
function statusCell(row) {
  const td = document.createElement("td");
  td.append(node("span", "mobile-label", "Status"));
  td.append(node("span", row.format_valid ? "status-pill valid" : "status-pill invalid",
    row.format_valid ? "✓ Valid" : "× Invalid"));
  return td;
}
function identifierCell(row) {
  const td = document.createElement("td");
  td.append(node("span", "mobile-label", "Identifier"));
  td.append(node("code", "identifier", row.normalized_identifier));
  if (row.original_input !== row.normalized_identifier) {
    td.append(node("span", "original", "Input: " + row.original_input));
  }
  if (row.entity_type === "COMPANY") {
    td.append(node("span", "field-sub", "Industry: " + (row.industry_code ?? "—")));
    td.append(node("span", "field-sub", "ROC no.: " + (row.registration_number ?? "—")));
  } else if (row.entity_type === "LLP") {
    td.append(node("span", "field-sub", "Prefix: " + (row.llpin_prefix ?? "—") + " · Suffix: " + (row.llpin_suffix ?? "—")));
    td.append(node("span", "field-sub", "Industry / ROC no.: not encoded"));
  }
  return td;
}
function detailsCell(row) {
  const td = document.createElement("td");
  td.append(node("span", "mobile-label", "Validation details"));
  if (row.format_valid) td.append(node("div", "success-detail", "Passes supported format checks"));
  const issues = node("ul", "issue-list");
  for (const error of row.errors) issues.append(node("li", "error-issue", error.message));
  for (const warning of row.warnings) issues.append(node("li", "warning-issue", warning.message));
  if (issues.childElementCount) td.append(issues);
  return td;
}
function renderRow(row) {
  const tr = document.createElement("tr");
  const llp = row.entity_type === "LLP";
  const entity = row.entity_type === "COMPANY" ? "Company" : llp ? "LLP" : "Unknown";
  const absent = llp ? "Not encoded in LLPIN" : "—";
  tr.append(statusCell(row), identifierCell(row), cell("Entity", entity),
    cell("Listing status", row.listing_status, null, llp ? "Not applicable" : "—"),
    cell("State / UT", row.state_name || row.state_code, row.state_name ? row.state_code : null, absent),
    cell("Incorporation year", row.incorporation_year, null, absent),
    cell("Classification", row.company_type_description || row.company_type_code,
      row.company_type_description ? row.company_type_code : null, llp ? "Not applicable" : "—"),
    detailsCell(row));
  return tr;
}
const filters = {
  all: () => true,
  valid: (r) => r.format_valid,
  invalid: (r) => !r.format_valid,
  companies: (r) => r.entity_type === "COMPANY",
  llps: (r) => r.entity_type === "LLP"
};
function renderResults() {
  if (!state.batch) return;
  const filtered = state.batch.results.filter(filters[state.filter]);
  const pages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  state.page = Math.min(state.page, pages);
  const start = (state.page - 1) * PAGE_SIZE;
  const visible = filtered.slice(start, start + PAGE_SIZE);
  const fragment = document.createDocumentFragment();
  for (const row of visible) fragment.append(renderRow(row));
  $("result-rows").replaceChildren(fragment);
  $("filter-empty").hidden = filtered.length !== 0;
  $("results-table").hidden = filtered.length === 0;
  $("result-count").textContent = filtered.length
    ? "Showing " + (start + 1) + "–" + (start + visible.length) + " of " + filtered.length
    : "0 matching identifiers";
  $("pagination").hidden = pages <= 1;
  $("previous-page").disabled = state.page === 1;
  $("next-page").disabled = state.page === pages;
  $("page-label").textContent = "Page " + state.page + " of " + pages;
  document.querySelectorAll("[data-filter]").forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.filter === state.filter));
  });
}
function showBatch(batch) {
  state.batch = batch;
  state.filter = "all";
  state.page = 1;
  const summary = batch.summary;
  for (const key of ["total", "valid", "invalid", "companies", "llps"]) $(key + "-count").textContent = summary[key];
  $("results-description").textContent = "Checked " + summary.total + " identifier" + (summary.total === 1 ? "" : "s")
    + ". Format validation only." + (summary.unknown ? " " + summary.unknown + " unrecognized format(s)." : "");
  $("empty-state").hidden = true;
  $("results-content").hidden = false;
  $("previous-results").hidden = true;
  renderResults();
}

async function validate(event) {
  event.preventDefault();
  if (state.pending) return;
  clearError();
  const identifiers = entries();
  if (!identifiers.length) { showError("Enter at least one identifier to continue."); return; }
  if (identifiers.length > MAX_IDENTIFIERS) {
    showError("This batch contains " + identifiers.length + " identifiers. The limit is " + MAX_IDENTIFIERS + ".");
    return;
  }
  // Count Unicode code points to match Python's string length.
  const tooLong = identifiers.findIndex((line) => Array.from(line).length > MAX_LENGTH);
  if (tooLong !== -1) {
    showError("Entry " + (tooLong + 1) + " is longer than " + MAX_LENGTH + " characters.");
    return;
  }
  const submittedText = input.value;
  setPending(true);
  try {
    const response = await fetch("/api/v1/validate", {
      method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ identifiers }), cache: "no-store"
    });
    if (!response.ok) {
      if (response.status === 413) throw new Error("The request is too large. Split it into smaller batches.");
      if (response.status === 422) throw new Error("The server rejected this batch. Check the entry limits and try again.");
      throw new Error("The validation service could not process the request. Please try again.");
    }
    const batch = await response.json();
    if (!batch.summary || !Array.isArray(batch.results)) throw new Error("Unexpected response from the validation service.");
    state.submittedText = submittedText;
    showBatch(batch);
    announce("Validation completed. " + batch.summary.valid + " valid and " + batch.summary.invalid + " invalid identifiers.");
    $("results-heading").focus({ preventScroll: true });
    $("results-heading").scrollIntoView({ block: "nearest" });
  } catch (error) {
    showError(error instanceof TypeError ? "Could not connect to the validation service. Check your connection and try again." :
      error instanceof SyntaxError ? "The validation service returned an unexpected response." : error.message, false);
  } finally {
    setPending(false);
  }
}
input.addEventListener("input", refreshInput);
$("load-example").addEventListener("click", loadExample);
$("empty-example").addEventListener("click", loadExample);
$("clear-input").addEventListener("click", clearInput);
form.addEventListener("submit", validate);
input.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
    event.preventDefault();
    form.requestSubmit();
  }
});
document.querySelectorAll("[data-filter]").forEach((button) => button.addEventListener("click", () => {
  state.filter = button.dataset.filter;
  state.page = 1;
  renderResults();
}));
$("previous-page").addEventListener("click", () => { state.page--; renderResults(); });
$("next-page").addEventListener("click", () => { state.page++; renderResults(); });
refreshInput();
