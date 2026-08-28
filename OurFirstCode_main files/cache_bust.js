const fs = require('fs');
const path = require('path');

const version = "v=202603071241";
const dir = "c:/Users/klenny/Downloads/all/OurFirstCode_main Files";

const files = ["story.html", "index.html"];

files.forEach(f => {
    const filePath = path.join(dir, f);
    if (fs.existsSync(filePath)) {
        let content = fs.readFileSync(filePath, "utf-8");

        // Match src="..." or href="..." ending in common extensions, optional query params
        content = content.replace(/(href|src)="([^"]+\.(?:css|js|png|jpg|jpeg|avif|webp))(?:\?[^"]*)?"/gi, `$1="$2?${version}"`);

        fs.writeFileSync(filePath, content, "utf-8");
        console.log(`Cache-busted: ${f}`);
    }
});
