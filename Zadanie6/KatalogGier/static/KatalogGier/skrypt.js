function WyswietlAPI(ktore){
    switch(ktore){
        case 1:
            window.open("/api");
            break;
        case 2:
            window.open("/api/bydate");
            break;
        case 3:
            window.open("/api/avaible");
            break;
        case 4:
            window.open("/api/last");
            break;
    }
}
document.getElementById("FormularzDodania").addEventListener("submit", function(e){
    e.preventDefault()

    const Tytul = document.getElementById("Tytul").value;
    const DataWydania = document.getElementById("DataWydania").value;
    const Tworcy = document.getElementById("Tworcy").value;
    const Wydawca = document.getElementById("Wydawca").value;
    const Dostepna = document.getElementById("Dostepna").value;
    const Multiplayer = document.getElementById("Multiplayer").value;
    const Coop = document.getElementById("Coop").value;

    const csfrToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

    fetch("api/dodaj",{
        method: "POST",

        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": csfrToken
        },

        body: JSON.stringify({
            Tytul: Tytul,
            DataWydania: DataWydania,
            Tworcy: Tworcy,
            Wydawca: Wydawca,
            Dostepna: Dostepna,
            Multiplayer: Multiplayer,
            Coop: Coop
        })
    })
})