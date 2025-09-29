/**
 * MediScope AI - Main JavaScript File
 * Handles client-side functionality for the medicine identification system
 */

// DOM Content Loaded Event
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

/**
 * Initialize the application
 */
function initializeApp() {
    // Initialize file upload functionality
    initFileUpload();
    
    // Initialize search functionality
    initSearch();
    
    // Initialize accessibility features
    initAccessibility();
    
    // Initialize form validation
    initFormValidation();
    
    // Initialize mobile optimizations
    initMobileOptimizations();
}

/**
 * File Upload Functionality
 */
function initFileUpload() {
    const fileInput = document.getElementById('fileInput');
    const imagePreview = document.getElementById('imagePreview');
    const previewImg = document.getElementById('previewImg');
    const uploadForm = document.getElementById('uploadForm');
    const uploadBtn = document.getElementById('uploadBtn');

    if (fileInput) {
        // File selection handler
        fileInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            handleFileSelection(file);
        });

        // Drag and drop functionality
        fileInput.addEventListener('dragover', function(e) {
            e.preventDefault();
            e.stopPropagation();
            this.classList.add('drag-over');
        });

        fileInput.addEventListener('dragleave', function(e) {
            e.preventDefault();
            e.stopPropagation();
            this.classList.remove('drag-over');
        });

        fileInput.addEventListener('drop', function(e) {
            e.preventDefault();
            e.stopPropagation();
            this.classList.remove('drag-over');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                this.files = files;
                handleFileSelection(files[0]);
            }
        });
    }

    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            if (!validateFileUpload()) {
                e.preventDefault();
                return false;
            }
            
            setLoadingState(uploadBtn, 'Processing Image...');
        });
    }

    /**
     * Handle file selection and preview
     */
    function handleFileSelection(file) {
        if (!file) {
            hideImagePreview();
            return;
        }

        // Validate file type
        if (!isValidFileType(file)) {
            showAlert('Invalid file type. Please select JPG, PNG, or GIF images only.', 'error');
            fileInput.value = '';
            hideImagePreview();
            return;
        }

        // Validate file size (16MB limit)
        if (file.size > 16 * 1024 * 1024) {
            showAlert('File too large. Please select an image smaller than 16MB.', 'error');
            fileInput.value = '';
            hideImagePreview();
            return;
        }

        // Show preview
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            imagePreview.style.display = 'block';
            previewImg.onload = function() {
                // Smooth scroll to preview
                imagePreview.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            };
        };
        reader.readAsDataURL(file);
    }

    function hideImagePreview() {
        if (imagePreview) {
            imagePreview.style.display = 'none';
        }
    }

    function isValidFileType(file) {
        const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif'];
        return allowedTypes.includes(file.type.toLowerCase());
    }

    function validateFileUpload() {
        const file = fileInput.files[0];
        if (!file) {
            showAlert('Please select an image file to upload.', 'error');
            return false;
        }
        return true;
    }
}

/**
 * Search Functionality
 */
function initSearch() {
    const searchForm = document.getElementById('searchForm');
    const medicineInput = document.getElementById('medicineInput');
    const suggestionButtons = document.querySelectorAll('.suggestion-btn');

    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            const medicineName = medicineInput.value.trim();
            
            if (!medicineName) {
                e.preventDefault();
                showAlert('Please enter a medicine name to search.', 'error');
                medicineInput.focus();
                return false;
            }

            const submitBtn = this.querySelector('button[type="submit"]');
            setLoadingState(submitBtn, 'Searching...');
        });
    }

    // Medicine suggestion buttons
    suggestionButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const medicineName = this.getAttribute('data-medicine');
            if (medicineInput) {
                medicineInput.value = medicineName;
                medicineInput.focus();
                
                // Add visual feedback
                this.classList.add('btn-primary');
                this.classList.remove('btn-outline-secondary');
                
                setTimeout(() => {
                    this.classList.remove('btn-primary');
                    this.classList.add('btn-outline-secondary');
                }, 1000);
            }
        });
    });

    // Auto-complete functionality (basic)
    if (medicineInput) {
        medicineInput.addEventListener('input', function() {
            // Remove any non-alphabetic characters except spaces and hyphens
            this.value = this.value.replace(/[^a-zA-Z\s\-]/g, '');
        });
    }
}

/**
 * Accessibility Features
 */
function initAccessibility() {
    // Add skip link for keyboard navigation
    addSkipLink();
    
    // Enhance keyboard navigation
    enhanceKeyboardNavigation();
    
    // Add ARIA labels where needed
    addAriaLabels();
    
    // Announce dynamic content changes to screen readers
    setupScreenReaderAnnouncements();
}

function addSkipLink() {
    const skipLink = document.createElement('a');
    skipLink.href = '#main-content';
    skipLink.className = 'skip-link';
    skipLink.textContent = 'Skip to main content';
    document.body.insertBefore(skipLink, document.body.firstChild);
}

function enhanceKeyboardNavigation() {
    // Focus management for modals and forms
    document.addEventListener('keydown', function(e) {
        // Escape key to close alerts
        if (e.key === 'Escape') {
            const alerts = document.querySelectorAll('.alert .btn-close');
            alerts.forEach(closeBtn => closeBtn.click());
        }
    });
}

function addAriaLabels() {
    // Add ARIA labels to buttons without text
    const buttons = document.querySelectorAll('button:not([aria-label])');
    buttons.forEach(btn => {
        const icon = btn.querySelector('i[class*="fa-"]');
        if (icon && !btn.textContent.trim()) {
            // Extract meaningful label from icon class
            const iconClass = icon.className;
            if (iconClass.includes('fa-close') || iconClass.includes('fa-times')) {
                btn.setAttribute('aria-label', 'Close');
            }
        }
    });
}

function setupScreenReaderAnnouncements() {
    // Create live region for announcements
    const liveRegion = document.createElement('div');
    liveRegion.setAttribute('aria-live', 'polite');
    liveRegion.setAttribute('aria-atomic', 'true');
    liveRegion.className = 'sr-only';
    liveRegion.id = 'live-region';
    document.body.appendChild(liveRegion);
}

/**
 * Form Validation
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(this)) {
                e.preventDefault();
                return false;
            }
        });

        // Real-time validation
        const inputs = form.querySelectorAll('input[required]');
        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });
        });
    });
}

function validateForm(form) {
    let isValid = true;
    const requiredFields = form.querySelectorAll('input[required]');
    
    requiredFields.forEach(field => {
        if (!validateField(field)) {
            isValid = false;
        }
    });
    
    return isValid;
}

function validateField(field) {
    const value = field.value.trim();
    let isValid = true;
    
    // Remove existing validation classes
    field.classList.remove('is-valid', 'is-invalid');
    
    if (field.hasAttribute('required') && !value) {
        field.classList.add('is-invalid');
        isValid = false;
    } else if (field.type === 'file' && value) {
        const file = field.files[0];
        if (file && !isValidFileType(file)) {
            field.classList.add('is-invalid');
            isValid = false;
        } else {
            field.classList.add('is-valid');
        }
    } else if (value) {
        field.classList.add('is-valid');
    }
    
    return isValid;
}

/**
 * Mobile Optimizations
 */
function initMobileOptimizations() {
    // Detect mobile device
    const isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
    
    if (isMobile) {
        // Add mobile-specific classes
        document.body.classList.add('mobile-device');
        
        // Optimize touch interactions
        optimizeTouchInteractions();
        
        // Handle orientation changes
        handleOrientationChange();
    }
}

function optimizeTouchInteractions() {
    // Increase touch target sizes
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(btn => {
        btn.style.minHeight = '48px';
        btn.style.minWidth = '48px';
    });
    
    // Add touch feedback
    document.addEventListener('touchstart', function(e) {
        if (e.target.classList.contains('btn')) {
            e.target.style.opacity = '0.8';
        }
    });
    
    document.addEventListener('touchend', function(e) {
        if (e.target.classList.contains('btn')) {
            setTimeout(() => {
                e.target.style.opacity = '';
            }, 100);
        }
    });
}

function handleOrientationChange() {
    window.addEventListener('orientationchange', function() {
        // Adjust layout after orientation change
        setTimeout(() => {
            window.scrollTo(0, 0);
        }, 100);
    });
}

/**
 * Utility Functions
 */
function setLoadingState(button, text) {
    if (!button) return;
    
    button.innerHTML = `<i class="fas fa-spinner fa-spin me-2"></i>${text}`;
    button.disabled = true;
    button.classList.add('btn-loading');
}

function showAlert(message, type = 'info') {
    // Create alert element
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    
    const icon = type === 'error' ? 'exclamation-triangle' : 
                 type === 'warning' ? 'exclamation-circle' : 'info-circle';
    
    alertDiv.innerHTML = `
        <i class="fas fa-${icon} me-2"></i>
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    
    // Insert at top of main content
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Scroll to alert
        alertDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
        // Auto-dismiss after 5 seconds for non-error messages
        if (type !== 'error') {
            setTimeout(() => {
                const closeBtn = alertDiv.querySelector('.btn-close');
                if (closeBtn) closeBtn.click();
            }, 5000);
        }
    }
    
    // Announce to screen readers
    announceToScreenReader(message);
}

function announceToScreenReader(message) {
    const liveRegion = document.getElementById('live-region');
    if (liveRegion) {
        liveRegion.textContent = message;
        setTimeout(() => {
            liveRegion.textContent = '';
        }, 1000);
    }
}

function isValidFileType(file) {
    const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif'];
    return allowedTypes.includes(file.type.toLowerCase());
}

/**
 * Global error handler
 */
window.addEventListener('error', function(e) {
    console.error('Global error:', e.error);
    showAlert('An unexpected error occurred. Please refresh the page and try again.', 'error');
});

/**
 * Service Worker registration for offline functionality (if needed)
 */
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        // Uncomment to enable service worker
        // navigator.serviceWorker.register('/sw.js')
        //     .then(registration => console.log('SW registered'))
        //     .catch(error => console.log('SW registration failed'));
    });
}

/**
 * Performance monitoring
 */
window.addEventListener('load', function() {
    // Log performance metrics
    if ('performance' in window) {
        const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
        console.log(`Page load time: ${loadTime}ms`);
    }
});
