# Citation graph

Streamlit loads the checked-in network.bundle.js locally. The Python dashboard sends the filtered network to the component. Dragging, zooming, freezing and highlighting run in the browser. Double-clicking a local node sends its publication ID back to Python.

After changing network.js, run `npm ci` and `npm run build` in this directory and include the rebuilt bundle. Keep the line limit so Streamlit recognizes inline JavaScript. Review THIRD_PARTY_LICENSES.txt when changing dependencies.
