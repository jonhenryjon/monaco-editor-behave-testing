const path = require('path');

const MonacoWebpackPlugin = require('monaco-editor-webpack-plugin');
const HtmlWebpackPlugin = require('html-webpack-plugin');

module.exports = {
    mode: 'development',
	entry: './src/index.js',
    stats: {
        warnings: true,
		errorDetails: true,
    },
	output: {
		clean: true,
		filename: 'js/[name].min.js',
        path: path.resolve(__dirname, 'src/dist'),
		publicPath: '/src/dist/'
	},
	module: {
		rules: [
			{
				test: /\.css$/,
				use: ['style-loader', 'css-loader']
			},
			{
				test: /\.ttf$/,
				use: ['file-loader']
			}
		]
	},
	plugins: [
		new MonacoWebpackPlugin({
        	languages: ['json'],
			publicPath: '/src/dist/'

    	}),
		new HtmlWebpackPlugin({
			template: 'src/index.html'
		})
	],
	devServer: {
		static: {
			directory: path.join(__dirname, 'src/dist'),
		},
		compress: true,
		port: 8080,
	}
};