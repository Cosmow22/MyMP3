Dropzone.autoDiscover = false;

const dropzone = new Dropzone("#music-dropzone", {
    paramName: "music",
    maxFiles: 1,
    maxFilesize: 100,
    acceptedFiles: ".mp3,audio/mpeg",
    clickable: "#browse-files",

    disablePreviews: true,

    addRemoveLinks: false,
});