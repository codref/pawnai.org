module.exports = {
    plugins: [
        require('autoprefixer')({
            overrideBrowserslist: ['> 0.5%', 'last 2 versions', 'not dead'],
            // stats: {} prevents browserslist from traversing parent directories
            // looking for browserslist-stats.json, which fails under Node.js
            // filesystem permission restrictions in Hugo v0.163+
            stats: {}
        })
    ]
};
