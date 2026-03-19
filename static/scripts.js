// scripts.js
// Handles drag-and-drop upload zone and loading spinner on form submit.

const uploadZone = document.getElementById('upload-zone');
const fileInput  = document.getElementById('file-input');
const fileList   = document.getElementById('file-list');
const submitBtn  = document.getElementById('submit-btn');

// ── Drag-and-drop ──────────────────────────────────────────────────
if (uploadZone) {

  // Click anywhere in the zone to open file browser
  uploadZone.addEventListener('click', () => fileInput.click());

  // Highlight zone when file is dragged over it
  uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.classList.add('drag-over');
  });

  // Remove highlight when drag leaves
  uploadZone.addEventListener('dragleave', () => {
    uploadZone.classList.remove('drag-over');
  });

  // Handle dropped files
  uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.classList.remove('drag-over');

    // Transfer dropped files into the file input element
    const dt = new DataTransfer();
    for (const file of e.dataTransfer.files) {
      dt.items.add(file);
    }
    fileInput.files = dt.files;
    renderFileList(fileInput.files);
  });

  // Handle files selected via the file browser dialog
  fileInput.addEventListener('change', () => {
    renderFileList(fileInput.files);
  });
}

// ── Render selected file chips ─────────────────────────────────────
function renderFileList(files) {
  if (!fileList) return;
  fileList.innerHTML = '';
  for (const file of files) {
    const span = document.createElement('span');
    span.className = 'badge bg-secondary p-2';
    span.textContent = `📄 ${file.name}`;
    fileList.appendChild(span);
  }
}

// ── Loading spinner on form submit ─────────────────────────────────
const form = document.querySelector('form');
if (form && submitBtn) {
  form.addEventListener('submit', () => {
    submitBtn.disabled = true;
    submitBtn.innerHTML = `
      <span class="spinner-border spinner-border-sm me-2"
            role="status" aria-hidden="true"></span>
      Analysing resumes… this may take a moment
    `;
  });
}