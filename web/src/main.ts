const startButton = document.getElementById("start") as HTMLButtonElement | null;

if (startButton){
    startButton.addEventListener("click", () => {
        startButton.hidden = true;

        let heading = document.getElementById("hero-heading") as HTMLHeadElement | null;
        if(!heading){
            heading = document.createElement("h2");
            heading.id = "hero-heading";
            heading.textContent = "Choose your hero";
            startButton.insertAdjacentElement("afterend", heading);
        }
        else{
            heading.hidden = false;
        }
    })
}