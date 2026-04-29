import * as monaco from 'monaco-editor';

const modeUri = monaco.Uri.parse("schema://user");
const model = monaco.editor.createModel(["{","","}"].join("\n"), modeUri);

monaco.languages.json.jsonDefaults.setDiagnosticsOptions({
    validate: true,
    schemas: [
        {
            uri: "http://my-schema.json",
            fileMatch: "schema://user",
            schema: {
                type: "object",
                properties: {
                    test: {
                        enum: ["foo", "bar"],
                    },
                },
            },
        },
    ],
});

monaco.editor.create(document.getElementById('editor-1'), {
    lineNumbers: "on",
    roundedSelection: false,
    scrollBeyondLastLine: false,
    model: model,
    theme: "vs-dark",
    language: "json",
});

const modal = document.getElementById("exampleModal");
const buttonShow = document.getElementById("submit");
const buttonHide = document.getElementById("close");

buttonShow.addEventListener("click", () => {
    modal.style.display="block";
    modal.style.background="rgba(50, 50, 50, 0.7)";
    modal.style.backdropFilter="blur(5px)";
    modal.className="modal fade show";
    modal.removeAttribute("aria-hidden");
});

buttonHide.addEventListener("click", () => {
    modal.style.display="none";
    modal.className="modal fade"
    modal.setAttribute("aria-hidden", true)
});