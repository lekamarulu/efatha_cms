const path = require("path");
const MiniCssExtractPlugin = require("mini-css-extract-plugin");
const CopyPlugin = require("copy-webpack-plugin");
const fs = require("fs");

// Configuration for Django integration
const DJANGO_DIR = path.resolve(__dirname);
const STATIC_DIR = path.join(DJANGO_DIR, "static");
const SRC_DIR = path.join(DJANGO_DIR, "src");

// Ensure directories exist
[STATIC_DIR].forEach((dir) => {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
});

module.exports = {
  mode: process.env.NODE_ENV === "production" ? "production" : "development",
  
  entry: {
    main: "./src/js/index.js",
  },
  
  devServer: {
    static: {
      directory: STATIC_DIR,
    },
    compress: true,
    port: 3000,
    hot: true,
    devMiddleware: {
      writeToDisk: true, // Write files to disk so Django can serve them
    },
    // Allow Django dev server to access webpack dev server
    headers: {
      "Access-Control-Allow-Origin": "*",
    },
  },
  
  module: {
    rules: [
      // JavaScript/ES6+ with Babel
      {
        test: /\.m?js$/,
        exclude: /node_modules/,
        use: {
          loader: "babel-loader",
          options: {
            presets: ["@babel/preset-env"],
          },
        },
      },
      
      // CSS with PostCSS (Tailwind)
      {
        test: /\.css$/i,
        use: [
          MiniCssExtractPlugin.loader,
          {
            loader: "css-loader",
            options: {
              sourceMap: true,
            },
          },
          {
            loader: "postcss-loader",
            options: {
              sourceMap: true,
            },
          },
        ],
      },
      
      // Images
      {
        test: /\.(png|svg|jpg|jpeg|gif|ico)$/i,
        type: "asset/resource",
        generator: {
          filename: "images/[name][ext]",
        },
      },
      
      // Fonts
      {
        test: /\.(woff|woff2|eot|ttf|otf)$/i,
        type: "asset/resource",
        generator: {
          filename: "fonts/[name][ext]",
        },
      },
    ],
  },
  
  plugins: [
    // Extract CSS into separate file
    new MiniCssExtractPlugin({
      filename: "css/[name].css",
      chunkFilename: "css/[id].css",
    }),
    
    // Copy static assets (images, fonts, etc.)
    new CopyPlugin({
      patterns: [
        {
          from: path.join(SRC_DIR, "images"),
          to: path.join(STATIC_DIR, "images"),
          noErrorOnMissing: true,
        },
        {
          from: path.join(SRC_DIR, "fonts"),
          to: path.join(STATIC_DIR, "fonts"),
          noErrorOnMissing: true,
        },
      ],
    }),
  ],
  
  output: {
    filename: "js/[name].js",
    chunkFilename: "js/[name].chunk.js",
    path: STATIC_DIR,
    clean: {
      keep: /\.gitkeep/,
    },
    publicPath: "/static/",
  },
  
  // Optimization
  optimization: {
    splitChunks: {
      cacheGroups: {
        vendor: {
          test: /[\\/]node_modules[\\/]/,
          name: "vendors",
          chunks: 'all',
          priority: 10,
          reuseExistingChunk: true,
        },
      },
    },
  },
  
  // Development settings
  devtool: process.env.NODE_ENV === "production" ? false : "source-map",
  
  target: "web",
  
  stats: {
    colors: true,
    modules: false,
    children: false,
    chunks: false,
    chunkModules: false,
  },
  
  watchOptions: {
    ignored: /node_modules/,
    aggregateTimeout: 300,
    poll: 1000,
  },
};
