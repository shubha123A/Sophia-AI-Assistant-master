$(document).ready(function() {
    $('.text').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },
    });

    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        amplitude: "1",
        speed: "0.30",
        autostart: true
    });

    $('.siri-message').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "fadeInUp",
            sync: true,
        },
        out: {
            effect: "fadeOutUp",
            sync: true,
        },
    });

    $("#MicBtn").click(function() {
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.playClickSound();
        eel.allCommands()();
    });

    // ✅ Add your chatbox code here
    $("#openChat").click(function () {
        $("#chatBox").toggle(); // show/hide chat box
        $("#textInput").focus(); // focus on input
    });

    // ✅ Common send function for Enter + Button
    function sendMessage() {
        let query = $("#textInput").val().trim();
        if (query !== "") {
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);

            // Play sound
            eel.playClickSound();

            // ✅ Show user message in chatbox
            $("#chatMessages").append(`<div class="user-message">${query}</div>`);

            // ✅ Call backend functions
            if (query.toLowerCase().startsWith("open")) {
                eel.openCommand(query)(function(response) {
                    if (response) {
                        $("#chatMessages").append(`<div class="assistant-message">${response}</div>`);
                    }
                });
            } else if (query.toLowerCase().includes("youtube")) {
                eel.PlayYoutube(query)(function(response) {
                    if (response) {
                        $("#chatMessages").append(`<div class="assistant-message">${response}</div>`);
                    }
                });
            } else {
                eel.allCommands(query)(function(response) {
                    if (response) {
                        $("#chatMessages").append(`<div class="assistant-message">${response}</div>`);
                    }
                });
            }

            // Clear input after sending
            $("#textInput").val("");
        }
    }

    // When clicking Send button
    $("#sendBtn").click(function () {
        sendMessage();
    });

    // Press Enter to send
    $("#textInput").keypress(function (e) {
        if (e.which === 13) {
            e.preventDefault();
            sendMessage();
        }
    });

    // ✅ Expose so Python can send messages back
    eel.expose(DisplayMessage);
    function DisplayMessage(message) {
        $("#chatMessages").append(`<div class="assistant-message">${message}</div>`);
    }

    eel.expose(ShowHood);
    function ShowHood() {
        $("#hood").show();
    }
});
