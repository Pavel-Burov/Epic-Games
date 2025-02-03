function moveToNext(current, nextId) {
    if (current.value.length === 1) {
        document.querySelector(`[name="${nextId}"]`).focus();
    }
}

function moveToPrevious(event, prevId) {
    if (event.key === 'Backspace' && !event.target.value) {
        document.querySelector(`[name="${prevId}"]`).focus();
    }
}

function isDigit(event) {
    const charCode = event.charCode || event.keyCode;
    return charCode >= 48 && charCode <= 57;
}

function handleVerificationCodePaste(event) {
    const clipboardData = event.clipboardData || window.clipboardData;
    const pastedData = clipboardData.getData('Text').trim();

    if (/^\d{6}$/.test(pastedData)) {
        const inputs = document.querySelectorAll('input[type="text"]');
        pastedData.split('').forEach((char, index) => {
            inputs[index].value = char;
        });
        inputs[inputs.length - 1].focus();
    }
    event.preventDefault();
}

// Add event listeners when document is loaded
document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('form');
    if (form) {
        form.addEventListener('paste', handleVerificationCodePaste);
    }
}); 