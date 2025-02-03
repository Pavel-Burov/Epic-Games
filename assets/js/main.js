function updateText() {
    const textElement = document.getElementById("responsiveText");
    const screenWidth = window.innerWidth;

    if (screenWidth <= 768) {
      textElement.textContent = "Get free Fortnite skins! Join our roulette and win exclusive items. Don’t miss out!";
    } 
      
    else {
      textElement.textContent = "Unlock free Fortnite skins! Participate in our exclusive roulette for a chance to win amazing items. Don’t miss out on this fantastic opportunity to enhance your game!";
    }
  }

  updateText();

  window.addEventListener("resize", updateText);