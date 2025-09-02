// VibeNames Application JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize application
    initializeApp();
});

function initializeApp() {
    // Auto-dismiss alerts after 5 seconds
    initializeAlerts();
    
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize form enhancements
    initializeForms();
    
    // Initialize search functionality
    initializeSearch();
    
    console.log('VibeNames application initialized');
}

function initializeAlerts() {
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

function initializeForms() {
    // Add loading state to form submissions
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function() {
            const submitButton = form.querySelector('button[type="submit"]');
            if (submitButton) {
                addLoadingState(submitButton);
            }
        });
    });
    
    // Auto-trim input values
    const textInputs = document.querySelectorAll('input[type="text"]');
    textInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            this.value = this.value.trim();
        });
    });
}

function initializeSearch() {
    const searchInput = document.querySelector('input[name="search"]');
    if (searchInput) {
        // Add search icon behavior
        const searchForm = searchInput.closest('form');
        if (searchForm) {
            searchInput.addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    searchForm.submit();
                }
            });
        }
    }
}

function addLoadingState(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...';
    button.disabled = true;
    
    // Restore button state after a delay (in case of errors)
    setTimeout(function() {
        button.innerHTML = originalText;
        button.disabled = false;
    }, 10000);
}

function removeLoadingState(button, originalText) {
    button.innerHTML = originalText;
    button.disabled = false;
}

// Utility Functions
function showAlert(message, type = 'info') {
    const alertContainer = document.querySelector('.container > .alert') ? 
        document.querySelector('.container > .alert').parentNode : 
        document.querySelector('main .container');
    
    const alertHTML = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i class="bi bi-${getAlertIcon(type)}"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    alertContainer.insertAdjacentHTML('afterbegin', alertHTML);
    
    // Auto-dismiss after 5 seconds
    setTimeout(function() {
        const newAlert = alertContainer.querySelector('.alert');
        if (newAlert) {
            const bsAlert = new bootstrap.Alert(newAlert);
            bsAlert.close();
        }
    }, 5000);
}

function getAlertIcon(type) {
    const icons = {
        'success': 'check-circle',
        'danger': 'exclamation-triangle',
        'warning': 'exclamation-triangle',
        'info': 'info-circle',
        'primary': 'info-circle',
        'secondary': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// API Helper Functions
async function apiRequest(url, options = {}) {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        },
    };
    
    const mergedOptions = { ...defaultOptions, ...options };
    
    try {
        const response = await fetch(url, mergedOptions);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Request failed');
        }
        
        return data;
    } catch (error) {
        console.error('API Request failed:', error);
        throw error;
    }
}

// Name Management Functions
async function createName(nameData) {
    try {
        const response = await apiRequest('/api/names', {
            method: 'POST',
            body: JSON.stringify(nameData)
        });
        
        showAlert('Name created successfully!', 'success');
        return response.data;
    } catch (error) {
        showAlert('Failed to create name: ' + error.message, 'danger');
        throw error;
    }
}

async function updateName(nameId, nameData) {
    try {
        const response = await apiRequest(`/api/names/${nameId}`, {
            method: 'PUT',
            body: JSON.stringify(nameData)
        });
        
        showAlert('Name updated successfully!', 'success');
        return response.data;
    } catch (error) {
        showAlert('Failed to update name: ' + error.message, 'danger');
        throw error;
    }
}

async function deleteName(nameId) {
    try {
        await apiRequest(`/api/names/${nameId}`, {
            method: 'DELETE'
        });
        
        showAlert('Name deleted successfully!', 'success');
        return true;
    } catch (error) {
        showAlert('Failed to delete name: ' + error.message, 'danger');
        throw error;
    }
}

async function searchNames(searchTerm) {
    try {
        const url = searchTerm ? `/api/names?search=${encodeURIComponent(searchTerm)}` : '/api/names';
        const response = await apiRequest(url);
        return response.data;
    } catch (error) {
        showAlert('Failed to search names: ' + error.message, 'danger');
        throw error;
    }
}

// Date Formatting Utilities
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    
    try {
        const date = new Date(dateString);
        return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], {
            hour: '2-digit',
            minute: '2-digit'
        });
    } catch (error) {
        return 'Invalid Date';
    }
}

function formatRelativeTime(dateString) {
    if (!dateString) return 'N/A';
    
    try {
        const date = new Date(dateString);
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMins / 60);
        const diffDays = Math.floor(diffHours / 24);
        
        if (diffMins < 1) return 'Just now';
        if (diffMins < 60) return `${diffMins} minutes ago`;
        if (diffHours < 24) return `${diffHours} hours ago`;
        if (diffDays < 7) return `${diffDays} days ago`;
        
        return formatDate(dateString);
    } catch (error) {
        return 'Invalid Date';
    }
}

// Keyboard Shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K for search focus
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        const searchInput = document.querySelector('input[name="search"]');
        if (searchInput) {
            searchInput.focus();
            searchInput.select();
        }
    }
    
    // Escape key to close modals
    if (e.key === 'Escape') {
        const openModal = document.querySelector('.modal.show');
        if (openModal) {
            const modal = bootstrap.Modal.getInstance(openModal);
            if (modal) {
                modal.hide();
            }
        }
    }
});

// Export functions for use in other scripts
window.VibeNames = {
    showAlert,
    createName,
    updateName,
    deleteName,
    searchNames,
    formatDate,
    formatRelativeTime,
    addLoadingState,
    removeLoadingState
};
